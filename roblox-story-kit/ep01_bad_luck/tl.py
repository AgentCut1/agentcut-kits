"""EP1 timeline: voice segments, face keys. python tl.py -> faces.json"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../lib')
from story import *
FPS, DUR, BLACK = 30, 55.2, 54.5
HIT1, HIT2 = 2.35, 44.6  # piano, vending machine
# file, in, out, timeline start, speaker, caption text
SEG = [('n1', 0, 2.2, .05, 'N', 'At twenty-one, everyone gets a superpower.'), ('n1', 2.66, 4.45, 2.95, 'N', 'Mine dropped a piano on my doctor.'),
       ('n1', 4.98, 6.9, 4.85, 'N', "It's bad luck. And it never hits me."), ('n1', 7.1, 8.68, 6.9, 'N', 'It hits whoever stands next to me.'),
       ('n1', 8.86, 12.5, 8.6, 'N', 'So my squad gave me a number, and one rule. Stay ten feet away.'), ('n1', 12.94, 15.82, 12.4, 'N', 'On my birthday, they pushed the cake over with a broom.'),
       ('n1', 16.32, 19.84, 15.75, 'N', 'Then Lord Fortune landed on our roof. The luckiest man alive.'), ('n1', 20.28, 24.36, 19.35, 'N', 'The Captain swung at him, and slipped on a grape. Our sniper hit a pigeon.'),
       ('fort2', 0, 3.98, 23.75, 'F', "Heads, you die. And it's always heads."), ('n1', 24.9, 27.4, 27.8, 'N', 'Everyone was down. So I crossed the line.'),
       ('fort2', 4.62, 6.74, 30.35, 'F', "And what's your power, loser?"), ('n1', 27.9, 29.26, 32.65, 'T', "Please don't come any closer."), ('n1', 29.78, 31.34, 34.2, 'N', 'So he came closer.'),
       ('n1', 31.88, 34.4, 35.95, 'N', 'Nobody had stood that close to me in three years.'), ('n1', 34.92, 35.84, 38.6, 'N', 'He flipped his coin.'), ('n1', 36.4, 36.82, 40.3, 'N', 'Tails.'),
       ('fort2', 8.14, 9.2, 41.1, 'F', 'What did you do?'), ('t_look', 3.08, 4.5, 42.5, 'T', 'Look up, bitch.'), ('n1', 37.42, 39.0, 45.55, 'N', 'The squad ran to hug me.'),
       ('n1', 39.3, 41.08, 47.25, 'N', 'Then they stopped. Ten feet.'), ('n1', 41.62, 43.31, 49.25, 'N', 'And the Captain stepped over it.'), ('cap1', .93, 1.68, 52.3, 'C', 'Worth it.')]
WORDS = [w for s in SEG for w in words(s, H+'/vo/')]
say = lambda who: lips([w for w in WORDS if w[3] == who])
KEYS = dict(
    hero=hold((0, e('hope')), (.5, e('neutral', px=.4, py=-.5)), (.95, e('up')), (2.3, e('up', mo=.5)), (2.75, e('neutral', px=.9, py=.2, by=.5, open=1.15)), (3.2, e('neutral', px=.9, by=.5, open=1.15)), (3.45, e('deadpan')),
              (5.85, e('deadpan', px=.95)), (6.3, e('deadpan')), (6.85, e('neutral')), (7.3, e('neutral', px=-1)), (7.8, e('neutral', px=1)), (8.2, e('sad')), (8.6, e('neutral')), (9.6, e('shock', py=.9)), (10.0, e('deadpan', py=.95)),
              (10.3, e('deadpan')), (12.3, e('hope')), (13.2, e('hope', py=.5)), (13.8, e('happy')), (15.1, e('smile', py=.6)), (15.4, e('sad', py=.8)), (15.75, e('neutral')),
              (28.9, e('angry')), (29.9, e('angry')), (30.4, e('scared')), (32.5, e('scared', sweat=.25)), (32.9, e('scared', sweat=.5, px=.2)), (33.7, e('scared', sweat=.95)), (34.1, e('scared', sweat=0)),
              (36.0, e('shock', mo=.1)), (36.5, e('shock', py=.8, ps=.8, mo=0)), (36.95, e('soft')), (37.5, e('soft', tear=.6, ms=.35)), (38.2, e('soft', tear=.5, ms=.6)), (42.2, e('deadpan', ms=.2)), (43.0, e('deadpan', byR=.7)), (43.98, e('smug', lid=0, ms=.7, sk=.5)),
              (45.5, e('grin')), (47.2, e('grin')), (48.35, e('smile')), (48.65, e('neutral', py=.3)), (48.85, e('sad')), (50.3, e('sad', py=.3)), (50.65, e('shock', mo=.2)), (51.05, e('wet', ms=.1)), (51.45, e('wet')), (53.4, e('happy')), (53.6, e('shock', py=-.9, mo=.3))),
    vil=hold((0, e('smug')), (17.9, e('smug', px=-.8)), (18.6, e('smug', px=.9, byR=.5)), (19.0, e('smug', ms=.9)), (21.2, e('deadpan')), (23.7, e('smug')), (24.95, e('smug', py=-.7)), (26.45, e('smug', ms=.8)), (27.45, e('grin', flat=.2, lid=-.2, ba=20, by=-.1)),
             (30.3, e('smug')), (30.75, e('smug', py=.8)), (31.2, e('smug')), (31.8, e('smug', flat=.2, ba=22, by=.3)), (32.4, e('grin', ba=20)), (34.1, e('angry', ms=.5, sk=.4)), (35.1, e('angry', mo=.25, teeth=.9, ms=.3)), (38.5, e('smug')), (39.1, e('smug', py=-.8)),
             (40.8, e('shock', py=.75, mo=.1)), (41.3, e('scared', px=0)), (42.2, e('scared')), (44.0, e('scared', mo=.1)), (44.08, e('up', ps=.42, open=1.35, mo=.7))),
    cap=hold((0, e('neutral')), (7.2, e('smug', lid=0, px=.6)), (7.45, e('scared', px=.9)), (10.2, e('neutral', py=.8)), (11.05, e('angry')), (19.3, e('roar')), (20.9, e('shock')), (21.75, e('dizzy')), (45.4, e('happy', mo=.5)), (47.5, e('shock')), (49.2, e('neutral')), (50.2, e('soft')), (51.6, e('happy')), (53.5, e('happy')), (53.62, e('up', mo=.3))),
    doc=hold((0, e('smile', py=.9)), (1.15, e('smile')), (1.6, e('grin', mo=.3)), (45.4, e('grin')), (47.5, e('shock'))),
    sni=hold((0, e('neutral')), (7.2, e('smile', px=-.7)), (7.9, e('scared', px=-.9)), (22.0, e('angry', px=.1)), (22.8, e('shock')), (24, e('dizzy')), (45.4, e('grin')), (47.5, e('shock'))))
LIP = dict(hero=say('T'), vil=say('F'), cap=say('C'), doc=lips([('wow', 1.2, 1.5, 'D'), ('great', 1.55, 1.95, 'D')]), sni=[])
USE = dict(hero=[(0, 16), (28.5, 55)], vil=[(16, 28), (30, 45)], cap=[(6.7, 12.4), (19.2, 29.2), (45.3, 55)], doc=[(0, 2.5), (45.3, 49.4)], sni=[(6.7, 8.7), (22, 23.1), (27.8, 29.3), (45.3, 49.4)])
CUTS = [0, 1.15, 2.1, 3.35, 4.8, 6.85, 8.55, 10, 12.35, 13.6, 15.05, 15.75, 17.35, 19.35, 20.55, 21.25, 22, 22.8, 23.75, 25.35, 26.9, 27.85, 29.2, 30.3, 32.55, 34.2, 36, 38.55, 39.2, 40.1, 40.85, 42.35, 43.98, 44.45, 45.5, 47.25, 48.4, 49.25, 50.6, 52.2, 53.5]
CAPS = captions(WORDS, hot={'piano', 'bad', 'ten', 'broom', 'pigeon', 'die', 'loser', 'tails', 'bitch', 'stopped'})
if __name__ == '__main__':
    json.dump({w: {str(f): face(KEYS[w], LIP[w], f/FPS, i) for f in range(int(DUR*FPS)) if any(a <= f/FPS < b for a, b in USE[w])} for i, w in enumerate(KEYS)}, open(H+'/faces.json', 'w'))
    for w in WORDS: print(f'{w[0]}@{w[1]:.2f}-{w[2]:.2f}', end=' ')
    print(); [print(f'{a:.2f}-{b:.2f}', ' '.join(x[0] for x in c), end=' | ') for a, b, c in CAPS]
