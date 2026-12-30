# Words for the shot list
`film_example.py` is a working film. Copy it. Units are metres. x = right, y = away from the camera, z = up.

```python
END = sect(0, 1)                                  # always the first line
S('You hit it in',                                # the words from the voice where the shot starts
  HL(seed=3),                                     # the place
  cam(0, 1.45, 2.8, 6),                           # the camera
  O_(lambda t: jp(t, .42), lambda t: t),          # who and what moves (as many as you like)
  hit=(.42,), amp=16, push=(1, 1.1))              # options
```
The start words must be in the voice, in order. A number instead of words means "this many seconds after the shot before".

## Camera
`cam(x, z, H, d, yaw=0)`: centre x and z, H = how many metres fit in the height of the picture, d = distance.
Ready: `XCU CU MCU MS FS WS XWS` for the hero, `JCU JMS JFS` for the tall man. `cm(CU, H=1.2)` changes one value.

## Places
- `HL()` lit hallway, `HD(5)` dark after 5 m, `F()` flat wall, `Fd()` flat and dark, `HO(0, 12)` 12 walls with holes in them
- `kind`: 0 wallpaper, 1 brick, 2 concrete, 3 steel. `seed` changes the stains.
- `PL('#D9BE7A')` one plain colour, `('street', {}, 'day')`, `('kitchen', {}, 'home')`, `('bedroom', {}, 'dusk')`
- light: `day noon cold home dusk night rain warmn rb rbd`

## People
- `Y(yr, x, y, yaw, pose, mood)` the hero. yr 0 to 10 grows his beard. `bust=True` for close-ups.
- `J_(x, y, yaw, pose)` the tall man
- `P_(c, x, y, yaw, pose, mood)` anybody. c is a name (`'THEO' 'MUM' 'GUARD'`...) or `extra(7)`
- `Bi(x, y, yaw)` the dog. `clip='sit'`, `mood`, `wag=0`
- pose: `stand walk run sit kneel cross hips point pointup hold give shrug droop think up2 fly`
- mood: `flat smile grin sad worry shock angry howl smug dead sleep scream stern`

## Movement
Any number can move: `lin(from, to, seconds)`, `ez(from, to, start, end)` (soft), `wob(middle, amount)`.
`pz('kneel', 'stand', .2, 1.1)` goes from one pose to another. `pd('stand', hR=(.6, -.1, 1.3))` puts the right hand somewhere.
Ready fights: `jp(t, .42)` he punches the tall man, `jhit(t, .35)` it hits him, `jfly` it flies through three walls, `yfly(t)` he flies through nine.
`dust(t, (x, y, z))`, `bits(t)`, `burst(A_(x, y, z), t, t0)`. Wrap your own drawing function in `O_(lambda t: ..., lambda t: t)`.

## Options
`push=(1, 1.15)` slow zoom, `pan=(-16, 16)`, `shake=2`, `hit=(.4,)` with `amp` 6 to 18, `flash=(.3,)`, `fadein=.5`, `loop=12` for things that repeat, `fx=[(.4, 'punch', -3)]` sounds.

## Your own hero
At the top of the film file:
```python
for c in Y_.values(): c['sp'].update(top='#F2C230', legs='#2D3A66', shoe='#C9574E', h=1.45); c['pal']['skin'] = '#F6F4F8'
```
`h` is the height. Hair functions: `h_short h_curls h_pony h_tufts h_none`, set with `c['pal']['hairfn'] = h_curls`. Draw one still after every change.

## A new place
A place is a function that builds what does not move. Put it in the film file:
```python
@S_
def seabed(sh):
    floor('#4E8FA8', tiles(sh, 1.2, '#3F7C94'))
    b = B(); box(b, (-9, 6, 0), (9, 6.2, 7), H_('#1E5478'), 0)
    [ball(b, (x, 4.5, 0), r, H_('#5B6E7C'), 20, (1, .8, .7)) for x, r in ((-3, .9), (2.6, 1.2), (4.4, .7))]
    b.obj('rocks', C.SET, False)
SEA = ('seabed', {}, 'cold')
```
Shapes: `box(b, low, high, colour, bevel)`, `ball(b, centre, radius, colour, detail, stretch)`, `tube(b, points, radii, colour)`.
