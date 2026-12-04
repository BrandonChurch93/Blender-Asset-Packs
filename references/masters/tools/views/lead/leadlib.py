"""Lead's shared bits: where things are, and how the second look is added to a weapon's published notes."""
import os, glob
V = '/home/user/workspace/mw/views'
R = '/home/user/workspace/wap2/references/masters/views'
BEGIN = '<!-- second look: begin. Added by the lead; everything above is the view maker\'s own notes. -->'
END = '<!-- second look: end -->'

def notes_path(code):
    f = glob.glob(f'{R}/{code}/*and back views - notes.md')
    assert len(f) == 1, (code, f)
    return f[0]

def append_notes(code):
    """Idempotent: cuts an older appended block and writes the present one."""
    p = notes_path(code); s = open(p).read()
    if BEGIN in s: s = s[:s.index(BEGIN)].rstrip() + '\n'
    add = []
    sl = f'{V}/second/{code}/second_look.md'; ld = f'{V}/lead/named/{code}.md'
    if os.path.exists(sl):
        t = open(sl).read().strip().split('\n')
        assert t[0].startswith('# '), sl
        body = [('#' + x) if x.startswith('## ') else x for x in t[1:]]
        add += ['## Second look', '',
                'A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.', ''] + body
    if os.path.exists(ld):
        add += ['', '## What the lead did with it', ''] + open(ld).read().strip().split('\n')
    if add: s = s.rstrip() + '\n\n' + BEGIN + '\n\n' + '\n'.join(add).strip() + '\n\n' + END + '\n'
    open(p, 'w').write(s)
    return bool(add)
