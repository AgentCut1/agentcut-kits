"""Catalogue: one function per reusable character, set and prop, so the graph can find them. Each returns (joints, face node, hair)."""
import cast, squad, props


def thirteen():
    """Thirteen, hero: orange hair, teal hoodie, 13 badge, red cape"""
    return cast.hero, cast.hface, cast.hhair


def lord_fortune():
    """Lord Fortune, villain: purple quiff, gold horns, crimson cape"""
    return cast.vil, cast.vface, cast.vhair


def captain():
    """the Captain: grey hair, moustache, navy and orange suit"""
    return squad.capt, squad.capf, squad.capthair


def doctor():
    """the Doctor: black bun, round glasses, white coat, clipboard"""
    return squad.doc, squad.docf, squad.dochair


def sniper():
    """the Sniper: pink bob, goggles, olive jacket, paint rifle"""
    return squad.sni, squad.snif, squad.snihair


def angry_pigeon():
    """angry pigeon: clean (pig) and pink-painted (pig2)"""
    return props.pig, props.pigH, props.pig2, props.pig2H


def prop_shelf():
    """props: piano, cake, broom, party hat, coin, grape, roller, vending machine"""
    return props.PROPS


def rooftop_set():
    """set: sunset city rooftop with Lucky Noodles sign and water tank"""
    import roof; return roof



def ivy_girl():
    """Ivy, adult: long black hair with teal tips, emerald top, cream jacket; plus cook props, giant fist, fries (lib/ivy.py)"""
    import ivy; return ivy.ivy, ivy.ivyf, ivy.ivyhair


def town_set():
    """set: golden-hour town square, fountain, growable shop-houses, crooked tower skyline, clock tower + rule plaque, wall, gate, sun (lib/town.py). house() grow() clock() sun_gap() gate()"""
    import town; return town


def townsfolk():
    """any number of original townspeople + statues: person(), crowd(), petrify() stone crawl, stone_all() cheap statue, stone_level() (lib/folk.py, lib/townies.py)"""
    import folk; return folk


def town_cast():
    """town story cast, no names: mom (grey bun), bro (younger brother, orange hair), mayor (top hat). Hero = Thirteen without cape (lib/townies.py)"""
    import townies; return townies.mom, townies.bro, townies.mayor


def town_fx():
    """effects: magic brick slam brick_fx, dust_fx at any height, stone shell burst shell_fx, gold ghost memory ghostify, crane + wrecking ball crane_fx (lib/townfx.py)"""
    import townfx; return townfx
