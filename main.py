import json, os, re

MOOD = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe',
        'angry': 'vent', 'excited': 'thrilling', 'lonely': 'company', 'bored': 'game'}

def words(s):
    return re.findall(r'[^\W_]+', s)

def names(s):
    return [w for w in words(s) if w != 'I' and w[0].isupper()]

f = sorted(x for x in os.listdir('/input') if x.endswith('.in'))[0]
c = json.load(open('/input/' + f, encoding='utf-8'))
msg = {w.lower() for w in words(c['message']) if len(w) > 2}
keep = []
for h in c['history']:
    if h.startswith('user: '):
        line = h[6:]
        if any(len(w) > 2 and w.lower() in msg for w in words(line)):
            keep += [n for n in names(line) if n not in keep]
reply = c['name'] + ', ' + MOOD[c['mood']] + '!'
if keep:
    reply += ' i remember ' + ' and '.join(keep) + '.'
reply += ' i am here for you always'
rem = []
for n in names(c['message']):
    if n not in rem:
        rem.append(n)
os.makedirs('/output', exist_ok=True)
open('/output/' + f[:-3] + '.out', 'w', encoding='utf-8').write(
    json.dumps({'reply': reply, 'remember': rem}) + '\n')
