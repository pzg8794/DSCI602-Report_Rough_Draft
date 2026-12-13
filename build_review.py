"""Compile the two TeX documents in a disposable directory; no scientific execution."""
from pathlib import Path
import argparse, hashlib, json, os, re, shutil, subprocess, tempfile

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True,help='New output directory')
    a=p.parse_args(); out=a.output.resolve()
    if out.exists(): raise SystemExit('Output must be a new directory; existing files are preserved.')
    src=Path(__file__).resolve().parent
    env=dict(os.environ, SOURCE_DATE_EPOCH='1797116400', FORCE_SOURCE_DATE='1', TZ='UTC')
    with tempfile.TemporaryDirectory(prefix='dsci602-review-build-') as tmp:
        b=Path(tmp)/'source';shutil.copytree(src,b)
        for name in ('main','supplement','main','supplement'):
            run=subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error',name+'.tex'],cwd=b,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
            if run.returncode: raise SystemExit(run.stdout)
        out.mkdir(parents=True)
        receipt={'scientific_execution_calls':0,'engine':'latexmk / pdfLaTeX / BibTeX','source_date_epoch':env['SOURCE_DATE_EPOCH'],'documents':{}}
        for name in ('main','supplement'):
            log=(b/(name+'.log')).read_text()
            warnings=[line for line in log.splitlines() if any(term in line for term in ('LaTeX Warning','Package hyperref Warning','Overfull','undefined'))]
            if warnings: receipt.setdefault('issues', []).append({'document': name, 'warnings': warnings})
            pdf=b/(name+'.pdf'); text=subprocess.check_output(['pdftotext','-raw',str(pdf),'-'],text=True); pages=text.split('\f');pages=[q for q in pages if q.strip()]
            if name=='main':
                refs=[i+1 for i,q in enumerate(pages) if re.search(r'^REFERENCES$',q,re.M)]
                if refs!=[9]: receipt.setdefault('issues', []).append({'document': name, 'references_pages': refs})
            shutil.copy2(pdf,out/(name+'.pdf'));shutil.copy2(b/(name+'.log'),out/(name+'.log'))
            shutil.copy2(b/(name+'.aux'),out/(name+'.aux'))
            receipt['documents'][name]={'pages':len(pages),'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'warnings':warnings,'references_start':refs[0] if name=='main' else None}
        shutil.copy2(b/'main.bbl',out/'main.bbl')
        shutil.copy2(b/'main.blg',out/'main.blg')
        (out/'BUILD-RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
        print(json.dumps(receipt,indent=2))
        if receipt.get('issues'): raise SystemExit('Build acceptance failed; inspect retained logs/receipt.')
if __name__=='__main__': main()
