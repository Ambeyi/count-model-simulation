"""Export theoretical count probabilities from a JSON scenario configuration."""
import argparse,csv,json
from pathlib import Path
from distributions import profile


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config',type=Path)
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    specs=json.loads(args.config.read_text(encoding='utf-8'))
    names=[s['name'] for s in specs]
    if not specs or any(not isinstance(n,str) or not n.strip() for n in names) or len(set(names))!=len(names):
        raise ValueError('Provide nonblank unique scenario names')
    detail,summaries=[],[]
    for spec in specs:
        probabilities,summary=profile(spec['model'],spec['mean'],spec.get('size'),spec.get('maximum',40))
        summaries.append(dict(scenario=spec['name'],**summary))
        detail.extend(dict(scenario=spec['name'],count=k,probability=p) for k,p in enumerate(probabilities))
    args.output.mkdir(parents=True,exist_ok=True)
    for name,rows in [('probabilities.csv',detail),('summary.csv',summaries)]:
        with (args.output/name).open('w',encoding='utf-8',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    print(f'Exported {len(summaries)} profiles and {len(detail)} probabilities')

if __name__=='__main__':main()
