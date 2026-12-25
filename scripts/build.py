"""Generate GitHub indexes using Python 3.9+ and its standard library."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
AREAS = {'A':'근사 알고리즘','C':'조합최적화','G':'그래프 이론'}
LABELS = {'미기록':'—','진행 중':'🔎 In progress','후보':'🟡 Candidate','부분 결과':'🔵 Partial result',
          '해결 보고':'🟣 Resolution reported','검토 완료':'🟢 Reviewed','철회':'⚪ Withdrawn'}

def cell(text):
    return text.replace('|',r'\|').replace('\n',' ')

def read(path):
    key = path.parent.name
    doc = path.read_text(encoding='utf-8')
    def require(condition, message):
        if not condition:
            raise ValueError(f'{path.relative_to(ROOT)} — {message}')
    require(re.fullmatch('[ACG][0-9]{2,}',key) and int(key[1:])>0,'번호 형식 오류')
    def field(name):
        hits = re.findall('^'+re.escape(name)+r'[ \t]*(.+)$',doc,re.M)
        require(len(hits)==1 and hits[0].strip(),f'{name} 항목을 한 번 작성하세요')
        return hits[0].strip()
    title = field('# ')
    require(title!='문제 제목','제목을 입력하세요')
    group = field('분류:')
    require(group.startswith(AREAS[key[0]]+' / '),'분야와 번호를 확인하세요')
    def section(name):
        found = re.findall(r'^## '+name+r'[ \t]*\n(.*?)(?=^## |\Z)',doc,re.M|re.S)
        require(len(found)==1 and found[0].strip(),f'{name} 본문이 필요합니다')
        return found[0].strip()
    section('문제')
    section('출처')
    def state(who):
        status = field(who+':')
        require(status in LABELS,who+' 상태 오류. 허용값 '+', '.join(LABELS))
        if status not in ('미기록','진행 중'):
            require(section(who+' 결과') not in ('—','-'),who+' 결과의 근거를 적으세요')
        return LABELS[status]
    ours, other = state('우리 팀'),state('외부 연구자')
    link = f'[{key}](problems/{key}/)'
    row = f'| {link} | {cell(title)} | {ours} | {other} |'
    credits = [cell(field('- '+label+' ')).removeprefix('— ').strip() for label in
               ('문제 선정자','증명 발견자와 역할','AI 모델과 용도')]
    files = []
    for folder in ('pdf','lean'):
        if any(f.is_file() and not f.name.startswith('.') for f in (path.parent/folder).rglob('*')):
            files.append(f'[{folder.upper() if folder=="pdf" else "Lean"}](problems/{key}/{folder}/)')
    return (key[0],int(key[1:])), row+' '+cell(group.split(' / ',1)[1])+' |', (
        row+' '+' | '.join(credits+[' · '.join(files) or '—'])+' |' if (ours,other)!=('—','—') else None)

def build():
    rows = {}
    for path in (ROOT/'problems').glob('*/README.md'):
        if path.parent.name == '_template':
            continue
        key,row,active = read(path)
        if key in rows:
            raise ValueError(f'번호 중복 {key}')
        rows[key] = (row,active)
    if not rows:
        raise ValueError('목록이 비었습니다')
    nav = ' · '.join(f'[{name}](#{name.replace(" ","-")})' for name in AREAS.values())
    index = [f'# Problem index · {len(rows)} questions','',nav,'',
             '[진행 및 결과](README.md) · [기본 400개 평가](BASE.md) · [추가 68개 평가](NOTES.md) · [해결과 반례](ARCHIVE.md) · [편집 방법](CONTRIBUTING.md)','',
             '번호를 누르면 명제와 출처를 볼 수 있습니다. —는 아직 기록이 없다는 뜻입니다. 두 열은 각각 독립적으로 관리합니다.']
    results = []
    for prefix,name in AREAS.items():
        keys = sorted(k for k in rows if k[0]==prefix)
        index.extend(['',f'## {name}','',f'{len(keys)}개','',
                      '| ID | Problem (문제) | Our team | External researchers | Topic · type |','|---|---|---|---|---|'])
        for k in keys:
            row,active = rows[k]
            index.append(row)
            if active:
                results.append(active)
    head = (ROOT/'README.md').read_text(encoding='utf-8')
    start,end = '<!-- index:start -->','<!-- index:end -->'
    if head.count(start)!=1 or head.count(end)!=1 or head.index(start)>=head.index(end):
        raise ValueError('README.md의 자동 생성 구간을 확인하세요')
    summary = [f'[Browse all {len(rows)} questions](PROBLEMS.md) · [Contributing](CONTRIBUTING.md) · [Reported resolutions and counterexamples](ARCHIVE.md)','',
               f'## Research progress · {len(results)} problems','']
    if results:
        summary += ['| ID | Problem | Our team | External researchers | Selected by | Proof contributors | AI used | Files |',
                    '|---|---|---|---|---|---|---|---|',*results]
    else:
        summary.append('No progress or results have been recorded yet.')
    return {'PROBLEMS.md':'\n'.join(index)+'\n',
            'README.md':head.split(start)[0]+start+'\n'+'\n'.join(summary)+'\n'+end+head.split(end)[1]}

if __name__=='__main__':
    for file,content in build().items():
        path = ROOT/file
        if '--check' in sys.argv:
            if not path.exists() or path.read_text(encoding='utf-8')!=content:
                sys.exit(f'{file} 갱신 필요. python3 scripts/build.py')
        elif '--validate' not in sys.argv:
            path.write_text(content,encoding='utf-8')
    print('OK')
