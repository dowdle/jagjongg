#!/usr/bin/env python3
"""The instructions (letter size, colour) and the booklet in the style of 1990s cartridge manuals: HTML, printed by Chrome."""
import subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True
from mkpics import boards
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'release'
im = lambda n, c='': f'<img src="img/{n}.png" class="{c}">'
scr = lambda n, c='': im('screen-' + n, 'scr ' + c)
tiles = lambda ids, c='t': ''.join(im(f'tile-{i:02}', c) for i in ids)
key = lambda *k: ' '.join(f'<kbd>{x}</kbd>' for x in k)
rows = lambda r, c='': f'<table class="{c}">' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in y) + '</tr>' for y in r) + '</table>'


def pad(labels=True):
    """A drawing of the controller of our own, with what the buttons do."""
    dark, mid, lite = '#26282c', '#3b3e44', '#d9dbe0'
    s = f'''<svg viewBox="0 0 560 400" class="pad" font-family="Noto Sans" font-weight="600">
<path d="M150 40 Q280 14 410 40 Q470 52 474 130 L462 330 Q456 382 400 384 L160 384 Q104 382 98 330 L86 130 Q90 52 150 40Z" fill="{dark}" stroke="#111" stroke-width="3"/>
<circle cx="168" cy="122" r="46" fill="{mid}"/><path d="M155 84h26v25h25v26h-25v25h-26v-25h-25v-26h25z" fill="#0f1012" stroke="#666" stroke-width="1.5"/>'''
    for x, y, t in ((340, 150, 'C'), (380, 122, 'B'), (420, 94, 'A')):
        s += f'<circle cx="{x}" cy="{y}" r="19" fill="#b3261e" stroke="#5d100c" stroke-width="2.5"/><text x="{x}" y="{y+7}" text-anchor="middle" font-size="19" fill="#fff">{t}</text>'
    for x, t in ((236, 'PAUSE'), (290, 'OPTION')):
        s += f'<rect x="{x}" y="92" width="38" height="14" rx="7" fill="#7b7f87"/><text x="{x+19}" y="122" text-anchor="middle" font-size="10" fill="{lite}">{t}</text>'
    s += f'<rect x="182" y="196" width="196" height="172" rx="12" fill="{mid}"/>'
    for i, t in enumerate('123456789*0#'):
        x, y = 194 + i % 3 * 60, 206 + i // 3 * 39
        s += f'<rect x="{x}" y="{y}" width="52" height="31" rx="5" fill="#15161a" stroke="#777"/><text x="{x+26}" y="{y+22}" text-anchor="middle" font-size="18" fill="{lite}">{t}</text>'
    if labels:
        for x, y, a, t, line in ((78, 104, 'end', 'Pointer', 'M82 100L124 116'), (490, 74, 'start', 'Deselect', 'M486 72L438 88'),
                                 (490, 126, 'start', 'Take', 'M486 122L400 122'), (490, 178, 'start', 'Undo', 'M486 174L358 156'),
                                 (236, 16, 'end', 'Pause', 'M240 14L254 88'), (330, 16, 'start', 'Options', 'M326 14L310 88')):
            s += f'<path d="{line}" stroke="#d08a00" stroke-width="2.5" fill="none"/><text x="{x}" y="{y}" text-anchor="{a}" font-size="17" fill="#222">{t}</text>'
    return s + '</svg>'


KEYS = (('1', 'Hint: one pair blinks (20 points)'), ('2', 'Mix the tiles that are left (300 points)'), ('3', 'New game'),
        ('4', 'Magnifier on / off'), ('5', 'Turn the board'), ('6', 'Music on / off'), ('7', 'The same board from the start'),
        ('8', 'Choose a layout'), ('9', 'High scores'), ('0', 'Sound effects on / off'), ('*', 'Pointer to the previous free tile'),
        ('#', 'Pointer to the next free tile'))
CREDITS = (('Scott Dowdle', 'Game layout, feature set, play testing and bug finding, wrangling (of Claude)'),
           ('Claude (Anthropic)', 'Program, music, sounds and turtle'),
           ('KMahjongg, KDE Games team', 'Game design and boards: Mathias Mueller, Mauricio Piacentini, Christian Krippendorf, alchark and others'),
           ('Tile pictures', 'Raquel Ravanini, Robert Buchholz, James L. Hammons, Eugene Trounev'),
           ('Two-player game', 'Inspired by Shanghai, published by Activision'),
           ('Development tools', 'Budfolk&rsquo;s compilers, linker and emulator for the Jaguar, with Moira, libco, Dear ImGui and SDL'),
           ('Also used', 'Inkscape, Pillow, Python, MiSTer'))
LEGAL = '''JagJongg is free software under the GNU General Public License, version 2 or later: you may use, copy, change and
pass it on under its terms. It comes without any warranty. It is a hobby project and not made, licensed or endorsed by Atari, KDE or
Activision. Atari and Jaguar are trademarks of their owner; all other names belong to their owners.'''
FLASH = '''A small number of people may have a seizure when they see flashing lights or certain patterns, as in video games. If you
or anyone in your family has epilepsy, ask a doctor before playing. Stop at once if you feel dizzy, if your sight changes, or if your eyes
or muscles twitch.'''
STUCK = (('Mix the rest', 'the tiles left change places; 300 points'), ('Take moves back', 'as many as you like, free'),
         ('This board from the start', 'the same deal; the clock goes on'), ('New game', 'a new deal'), ('Another layout', 'choose another board'),
         ('Title screen', 'leave the game'))
suits = lambda c: rows((('Characters', tiles(range(0, 9), c)), ('Bamboos', tiles(BAM, c)), ('Dots', tiles(DOT, c)), ('Winds', tiles(range(27, 31), c)),
                      ('Dragons', tiles(range(31, 34), c)), ('Flowers', tiles(range(34, 38), c)), ('Seasons', tiles(range(38, 42), c))), 'suits')
BAM, DOT = range(9, 18), range(18, 27)


# ---------------------------------------------------------------- the instructions
def instructions():
    def page(title, body):
        page.n += 1
        return f'<section><h1>{title}</h1>{body}<footer><span>JagJongg 1.1</span><span>{page.n}</span></footer></section>'
    page.n = 1
    b = boards()
    css = '''@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}body{margin:0;font:10.6pt/1.5 "Noto Sans";color:#1d2420;-webkit-print-color-adjust:exact}
section{width:8.5in;height:11in;padding:.7in .8in .8in;position:relative;page-break-after:always;overflow:hidden}
h1{font:800 25pt/1.1 Montserrat;color:#0a5a2c;margin:0 0 .18in;padding-bottom:.08in;border-bottom:3px solid #e8a21c}
h2{font:700 13.5pt/1.2 Montserrat;color:#8c1c10;margin:.2in 0 .06in}p{margin:.06in 0 .1in}
.scr{border-radius:5px;display:block;width:100%}.two{display:grid;grid-template-columns:1fr 1fr;gap:.28in}.three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.2in}
.four{display:grid;grid-template-columns:repeat(4,1fr);gap:.14in}figure{margin:0}figcaption{font-size:9pt;color:#4a554d;margin-top:3px;line-height:1.35}
table{border-collapse:collapse;width:100%}td{padding:4px 8px 4px 0;vertical-align:top;border-bottom:1px solid #dfe5df}
.suits td{vertical-align:middle;border:0;padding:3px 10px 3px 0}.suits td:first-child{width:1.1in;font-weight:600}.t{height:.5in;margin-right:4px}
kbd{font:700 9pt "Noto Sans";background:#23262b;color:#fff;border-radius:4px;padding:1px 6px;white-space:nowrap}
.k td:first-child{width:.5in}ul,ol{margin:.05in 0;padding-left:.24in}li{margin:.04in 0}
footer{position:absolute;left:.8in;right:.8in;bottom:.4in;display:flex;justify-content:space-between;font-size:9pt;color:#6a756d}
.cover{background:radial-gradient(ellipse at 50% 55%,#13803f,#04331a 78%);color:#fff;text-align:center;padding-top:1in}.cover .logo{width:6.2in}.cover .turtle{width:6.7in;margin:.45in auto .5in;display:block}
.cover h2{color:#ffd968;font-size:20pt;margin:0 0 .12in}.cover p{font-size:12.5pt}.note{background:#fdf4dc;border-left:4px solid #e8a21c;padding:.08in .15in;margin:.12in 0}
.boards{display:grid;grid-template-columns:repeat(9,1fr);gap:.1in .1in;text-align:center;font-size:6.7pt;line-height:1.2}.boards svg{width:100%;height:.72in;display:block;margin-bottom:2px}.boards i{color:#7a857d;font-style:normal}
.small{font-size:9pt;color:#4a554d}.pad{width:100%}'''
    fig = lambda n, t: f'<figure>{scr(n)}<figcaption>{t}</figcaption></figure>'
    h = f'''<section class="cover">{im('logo','logo')}{im('turtle','turtle')}<h2>Instructions</h2><p>Mahjongg solitaire for the Atari Jaguar<br>
71 boards &middot; four tile sets &middot; one or two players &middot; controller or mouse</p></section>'''
    h += page('Quick start', f'''<div class="two"><div><h2>What you need</h2><p>The file <b>jagjongg-1.1.j64</b> and one of these:</p>
<ul><li><b>A Jaguar with a GameDrive</b> (or another flash cartridge that takes 4 MB games): copy the file to the memory card and choose it in the menu.</li>
<li><b>A MiSTer</b> with the Jaguar core: copy the file to the core&rsquo;s games folder and load it from the menu.</li>
<li><b>An emulator</b> that takes 4 MB cartridges.</li></ul></div><div>{fig('title','The title screen. Left alone for a minute, it puts on a little show.')}</div></div>
<h2>Your first game</h2><ol><li>Press {key('B')} on the title screen.</li><li>Move the arrow to a tile and press {key('B')}: it lights up.</li>
<li>Move to a second tile with the same picture and press {key('B')} again. Both tiles go.</li><li>Clear the whole board and you win.</li></ol>
<p>Can&rsquo;t find a pair? Press {key('1')} for a hint. Made a mistake? Press {key('C')} to take it back. New to the game? Choose <b>Tutorial</b> on the title screen: seven short lessons to play through.</p>
<h2>With a mouse</h2><p>JagJongg works with an <b>Atari ST mouse</b> in either controller port and finds it by itself after a little movement. On a MiSTer, set
Port 1 or Port 2 to &ldquo;Mouse&rdquo; in the core&rsquo;s menu. An Amiga mouse is wired differently and does not work.</p>
<div class="note"><b>Saving on a MiSTer:</b> the core writes saved games to the memory card when you open its menu. Open it once before you switch off, and your scores and settings are kept.</div>
<h2>Please read before playing</h2><p class="small">{FLASH}</p>''')
    h += page('The rules', f'''<p>The board has pairs of tiles, stacked in layers. Take them away two by two until nothing is left. Two rules decide what you can take:</p>
<div class="two"><div><h2>1. The tiles must match</h2><p>Same suit <i>and</i> same number. The suits are characters, bamboos and dots, each from 1 to 9. Winds and dragons match their own kind.</p>
<p><b>The exceptions:</b> any flower (pink) goes with any other flower, and any season (blue) goes with any other season.</p></div>
<div><h2>2. Both tiles must be free</h2><p>A tile is free when nothing lies on top of it <i>and</i> it could slide out to the left or to the right. A tile with a neighbor on both sides is stuck, and so is one with even part of another tile on it.</p></div></div>
<h2>All the tiles</h2>{suits('t')}<p>There are four of each character, bamboo, dot, wind and dragon on a full board of 144, and one of each flower and season. Boards with fewer or more tiles vary.</p>
<div class="note"><b>Every deal can be won.</b> The game builds each board backwards from a solution. If you get stuck, there was a better choice somewhere along the way.</div>''')
    h += page('The controls', f'''<div class="two" style="align-items:center"><div>{pad()}</div><div>{rows(((key('D-pad'),'Move the pointer; the longer you hold it, the faster it goes'),(key('B'),'Take a tile; also choose anything in the menu'),
(key('A'),'Deselect; close a menu'),(key('C'),'Undo: take back a move, as often as you like'),(key('Pause'),'Take a break: the board is hidden and the clock stops'),(key('Option'),'All options'),(key('*')+' + '+key('#'),'Together: back to the title screen, from anywhere')))}</div></div>
<h2>The number keys</h2><div class="two">{rows([(key(a),b) for a,b in KEYS[:6]],'k')}{rows([(key(a),b) for a,b in KEYS[6:]],'k')}</div>
<h2>The mouse</h2>{rows((('<b>Left button</b>','Take a tile, open a menu, choose a line'),('<b>Right button</b>','Deselect; with nothing selected, undo')))}
<div class="note">{key('*')} and {key('#')} together give up the running game without asking. Every other way out asks first.</div>
<p>You don&rsquo;t have to remember any of this: {key('Pause')} shows the full list during a game.</p>''')
    h += page('The game screen', f'''<div class="two"><div>{fig('hint','A hint: the two blue tiles go together. The magnifier at the side shows the tile under the pointer.')}</div><div>{fig('menu-game','The Game menu. The keys on the right do the same without opening it.')}</div></div>
<h2>The bar at the top</h2>{rows((('<b>Game</b>','New game, the same board again, layouts, two players, mixing, high scores, pause, exit'),('<b>Options</b>','Turn the board, magnifier, music, effects, tiles and background, next tune, all options'),
('<b>Help</b>','The tutorial, the list of buttons, About JagJongg. A running game is kept.'),('<b>Hint, Undo</b>','The same as '+key('1')+' and '+key('C')),('<b>Arrows</b>','Turn the board: look at it from the next of its four corners'),
('<b>Two bars</b>','Pause'),('<b>Tiles, clock</b>','How many tiles are left, and your time')))}
<h2>When no pair is left</h2><div style="display:grid;grid-template-columns:2.35in 1fr;gap:.28in"><div>{scr('no-more-matches')}</div><div>{rows([(f'<b>{a}</b>',b) for a,b in STUCK])}</div></div>''')
    h += page('Points and high scores', f'''<div class="two"><div>{rows((('Each tile of the board','<b>+20</b>'),('Each second under 20 minutes','<b>+1</b>'),('Each hint','<b>&minus;20</b>'),('Each mixing','<b>&minus;300</b>')))}
<p>The points are the same as in KMahjongg. An example: the Default board has 144 tiles. Cleared in 12:34 without help, that is 2880 for the tiles and 446 for the time: <b>3326 points</b>.</p>
<p>Undo costs nothing but time.</p></div><div>{fig('scores-ten','Each board with scores has its own tab.')}</div></div>
<h2>The lists</h2><p>Each board has its own list of the ten best. After a win the game asks whether to save your score. The cartridge&rsquo;s save chip is small, so there is room for 38 scores in all; when it is full, the lowest score of the board with the most entries makes room.</p>
<p><b>With a GameDrive</b> (firmware 1.11 or newer) scores and options are also kept on its memory card, in the file <b>JAGJONGG.SAV</b>. Scores already in the save chip are taken over. Wait until &ldquo;Saving to the cartridge&rdquo; (or &ldquo;to the card&rdquo;) has gone before you switch off. Scores need the clock: with &ldquo;Clock and high scores&rdquo; off, you play just for fun.</p>
<h1 style="margin-top:.15in">Two players</h1><div class="two"><div><p>Take turns on the same board, one pair each, against the clock. Between turns the board is covered, so nobody can plan ahead on the other&rsquo;s time.</p>
<ul><li>A turn lasts 10 to 120 seconds; 30 is normal.</li><li>No pair when the time is up: the turn is lost.</li><li>When no pair is left, the tiles are mixed by themselves.</li><li>The player with the lower average time per turn wins.</li></ul><p>Start it with <b>Two players</b> on the title screen or in the Game menu. Use a controller each, or share one.</p></div><div>{scr('two-players')}</div></div>''')
    h += page('Options and looks', f'''<div class="two" style="padding:0 .45in"><div>{fig('options','All options, on the Option button')}</div><div>{fig('looks','Tiles and backgrounds: click one to see it')}</div></div>
{rows((('<b>Tune</b>','Jade Garden and three others, or all in turn'),('<b>Default board</b>','The board a new game starts with'),('<b>New game deals</b>','The same board, the next one or a random one'),
('<b>Seen from</b>','Which corner you look at the board from'),('<b>Clock and high scores</b>','Off for a game without hurry'),('<b>Pointer speed</b>','Three speeds, for controller and mouse'),('<b>Two players: a turn</b>','How long a turn may take')))}
<h2>Four tile sets</h2><div class="four">{fig('tiles-0','Default')}{fig('tiles-1','Classic')}{fig('tiles-2','Traditional')}{fig('tiles-3','Imperial Jade')}</div>
<h2>Backgrounds</h2><div class="four">{fig('background-coat','Jaguar coat')}{fig('background-ember','Ember')}{fig('background-twilight','Twilight')}{fig('background-night-sky','Night sky')}</div><p class="small">There are also the green felt and 16 plain colors. Your options are saved in the cartridge, and on the card of a GameDrive.</p>''')
    h += page('The 71 boards', '<p>Choose one with ' + key('8') + '. The number is the count of tiles.</p><div class="boards">' + ''.join(f'<div>{s}{n}<br><i>{c}</i></div>' for n, c, s in b) + '</div>')
    h += page('Tips, problems, credits', f'''<div class="two"><div><h2>Playing well</h2><ul><li>Take the high stacks and long rows down first. They hide the most.</li><li>When three of a kind are free, think about which two to take. The fourth may lie under one of them.</li><li>When all four are free, take them all.</li>
<li>Turn the board with {key('5')} to look behind a stack.</li><li>As long as you follow only the hints from the start, the board stays winnable.</li></ul></div>
<div><h2>If something goes wrong</h2><p><b>The mouse does nothing.</b> Move it a little first. On a MiSTer, check that the port is set to &ldquo;Mouse&rdquo;.</p><p><b>Scores are gone.</b> On a MiSTer, open the core&rsquo;s menu before switching off.</p><p><b>The picture stays black.</b> Your cartridge or emulator may not take 4 MB games.</p><p><b>Found a bug?</b> Tell us at <b>github.com/dowdle/jagjongg</b>. The newest version and the source code are there, too.</p></div></div>
<h2>Credits</h2>{rows([(f'<b>{a}</b>',c) for a,c in CREDITS])}<h2>License</h2><p class="small">{LEGAL}</p>''')
    return css, h


# ---------------------------------------------------------------- the booklet
def booklet():
    css = '''@page{size:4.75in 6.75in;margin:0}*{box-sizing:border-box}body{margin:0;font:500 9.7pt/1.43 "Noto Sans";font-stretch:75%;color:#161616;-webkit-print-color-adjust:exact}
section{width:4.75in;height:6.75in;padding:.36in .42in .5in;position:relative;page-break-after:always;overflow:hidden;background:linear-gradient(#c3c5c8,#f7f7f7 24%,#fff 60%,#f1f1f1)}
.mark{position:absolute;width:4.5in;left:.35in;top:2.1in;opacity:.13}section>*:not(.mark){position:relative}
h1{font:800 13.5pt/1 Montserrat;letter-spacing:.07em;text-transform:uppercase;text-align:center;margin:0 -.12in .16in;padding:.085in 0;border-radius:.2in;color:#111;border:1.5px solid #333;
background:repeating-radial-gradient(ellipse at 18% 130%,#8d9095 0 7px,#d9dbde 13px 19px,#a5a8ad 26px);box-shadow:inset 0 2px 2px #fff,inset 0 -2px 3px #555,1px 2px 2px #777;text-shadow:0 0 5px #fff,0 0 5px #fff,0 0 3px #fff}
h2{font:800 9.6pt/1.2 Montserrat;letter-spacing:.06em;text-transform:uppercase;margin:.13in 0 .035in}p{margin:0 0 .075in}ul,ol{margin:0 0 .07in;padding-left:.17in}li{margin:.025in 0}
section>footer{position:absolute!important;bottom:.2in;left:0;right:0;text-align:center;font:700 8.5pt Montserrat}
.scr{display:block;width:100%;filter:grayscale(1) contrast(1.05) brightness(1.18);border:2px solid #222;border-radius:4px}.r{float:right;width:1.75in;margin:.02in 0 .07in .13in}.mid{width:2.55in;margin:.06in auto .1in}.low{width:2.1in}
table{border-collapse:collapse;width:100%;margin-bottom:.06in}td{padding:1.8px 7px 1.8px 0;vertical-align:top}.t{height:.3in;margin-right:2px;filter:grayscale(1)}.suits td{vertical-align:middle;padding:2px 6px 2px 0}.suits td:first-child{font-weight:700;width:.8in}
kbd{font:800 8.4pt "Noto Sans"}.keys td:first-child{width:.3in;font-weight:800}.b td:first-child{font-weight:700;width:1.25in}.dots td:last-child{text-align:right;width:.4in}
.toc div{display:flex;margin:.125in 0;font-weight:600;font-size:10.8pt}.toc i{flex:1;border-bottom:1.5px dotted #444;margin:0 5px 4px}
.cover{background:radial-gradient(ellipse at 50% 48%,#17914a,#03301a 80%);padding:0}.cover .logo{width:4.2in;margin:.38in auto 0;display:block}.cover .turtle{position:absolute!important;width:4.75in;left:-.02in;top:1.75in;transform:rotate(-14deg);max-width:none}
.bar{position:absolute!important;left:0;right:0;bottom:0;height:.92in;background:#0b0b0d;border-top:3px solid #e8a21c;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:0 .35in;font:800 10.5pt/1.35 Montserrat;letter-spacing:.05em}.bar span:last-child{text-align:right;color:#f0b030}
.fine{font-size:8.6pt;line-height:1.4}.back{background:#0b0b0d;color:#ddd;text-align:center;padding-top:.7in}.back .logo{width:2.9in}.back .turtle{width:2.7in;margin:.35in auto;display:block}
.lines div{border-bottom:1px solid #666;height:.29in}.pad{width:3.75in;display:block;margin:0 auto .06in;filter:grayscale(1)}.score{width:100%}.score td,.score th{border:1px solid #777;height:.27in;padding:0 5px;text-align:left;font-size:8pt}'''
    pages, toc = [], []

    def page(title, body, listed=True):
        n = len(pages) + 1
        if title and listed:
            toc.append((title, n))
        pages.append(f'<section>{im("shadow","mark")}{f"<h1>{title}</h1>" if title else ""}{body}<footer>{n}</footer></section>')
    pages.append('')                                      # page 1: the contents
    page('Introduction', f'''<p>Long ago, says the story we just made up, a turtle set out to carry the world on its back. The world was heavy. So the turtle traded it for something more fun: a mahjongg board.</p>
<p>It has been carrying tiles ever since: dots and bamboos, winds and dragons, flowers and seasons, stacked so cleverly that nobody could take them all away. Or could they?</p>
<p>Clear your eyes, sharpen your claws and take the tiles off, pair by pair, until the turtle can stretch its legs again. There are 71 boards to clear, and every single deal can be won.</p>{scr('board','mid')}<p>Play alone against the clock, or challenge a friend to a race of wits on the same board. And if you leave the turtle alone for a minute, watch closely. It gets restless.</p>''')
    page('Getting started', f'''{scr('title','r')}<ol><li>Make sure your Jaguar is switched off.</li><li>Plug in the controller, or an Atari ST mouse if you have one. Either port will do.</li><li>Insert the JagJongg cartridge and switch on.</li><li>Press <kbd>B</kbd> on the title screen to play.</li></ol>
<h2>No cartridge?</h2><p>Copy the file jagjongg-1.1.j64 to the memory card of your flash cartridge or MiSTer and choose it there. It is a 4 megabyte game.</p>
<h2>The title screen</h2>{rows((('Tutorial','Seven short lessons. Start here if you are new to the game.'),('Two players','Take turns against a friend.'),('Layouts','Choose one of the 71 boards.'),('High scores','The ten best of each board.'),('Options','Change the way the game looks, sounds and plays.'),('About','The people behind the game.')),'b')}''')
    page('Game controls', f'''{pad()}{rows((('D-pad','Moves the pointer. Hold it to go faster.'),('B','Takes a tile. Take a second one to match them. Also chooses in menus.'),('A','Lets go of the tile you took. Closes a menu.'),('C','Undo. Takes back your last move, and the one before, and so on.'),('PAUSE','Hides the board and stops the clock.'),('OPTION','Opens the options screen.'),('* and # together','Back to the title screen, from anywhere. This gives up your game!')),'b')}''')
    page('', f'''<h2>Keypad controls</h2>{rows(KEYS,'keys')}<h2>Mouse controls</h2>{rows((('Left button','Takes a tile, opens menus, chooses.'),('Right button','Lets go of a tile. With no tile taken: undo.')),'b')}
<p>The game finds the mouse by itself after you move it a little. On a MiSTer, first set the port to &ldquo;Mouse&rdquo; in the menu of the Jaguar core. Do not use an Amiga mouse; it is wired differently.</p><h2>Forgot a button?</h2><p>Press PAUSE. The whole list is there while your game waits.</p>''')
    page('The tiles', f'''<p>A full set has 144 tiles. Look closely: the same number is not enough, the suit must be the same too.</p>{suits('t')}
<p>There are four of each character, bamboo, dot, wind and dragon.</p><h2>Flowers and seasons</h2><p>These are the rule breakers. There is only one of each, so any flower goes with any other flower, and any season goes with any other season. On the screen, flowers are pink and seasons are blue.</p>''')
    page('How to play', f'''<p>Take away two matching tiles at a time. Clear the whole board to win.</p><h2>Free tiles</h2><p>You can only take a tile that is free. A tile is free when</p><ul><li>no other tile lies on top of it, not even partly, and</li><li>it could slide out to the left or to the right.</li></ul>
<div style="text-align:center;margin:.1in 0"><svg viewBox="0 0 300 74" style="width:3.3in">{''.join(f'<rect x="{x+4}" y="{y+4}" width="38" height="50" rx="4" fill="#777"/><rect x="{x}" y="{y}" width="38" height="50" rx="4" fill="{c}" stroke="#222" stroke-width="1.5"/><text x="{x+19}" y="{y+30}" font-size="10.5" font-weight="700" text-anchor="middle" fill="{f}">{t}</text>' for x,y,c,t,f in ((50,14,'#fff','FREE','#000'),(89,14,'#999','stuck','#222'),(128,14,'#999','stuck','#222'),(167,14,'#999','stuck','#222'),(206,14,'#fff','FREE','#000')))}</svg></div>
<h2>Making a match</h2><ol><li>Move the pointer to a free tile and press <kbd>B</kbd>. It lights up.</li><li>Move to its twin and press <kbd>B</kbd> again.</li><li>Both tiles are gone, and perhaps some others are free now.</li></ol><p>If the second tile does not match, it is taken instead of the first. No harm done.</p>''')
    page('The game screen', f'''{scr('hint','mid')}<p>The bar at the top holds the menus GAME, OPTIONS and HELP. Beside them are:</p>{rows((('Hint','Shows a pair, for 20 points.'),('Undo','Takes back a move, for free.'),('Round arrows','Turn the board. See it from all four corners and find what hides behind the stacks.'),('Two bars','Pause.'),('Tiles','How many are left.'),('Clock','Your time so far.')),'b')}
<h2>The magnifier</h2><p>It shows the tile under the pointer in large, always where it covers the least. Press <kbd>4</kbd> to put it away.</p>''')
    page('No more matches!', f'''{scr('no-more-matches','r')}<p>It happens to the best. Every deal can be won, but not every choice leads there. When no pair is left you can</p>{rows([(a,b[0].upper()+b[1:]+'.') for a,b in STUCK],'b')}<p>Stubborn players take moves back until they find the wrong turn. It costs only time.</p>
<h2>Hints</h2><p>As long as you have followed the game&rsquo;s own solution, a hint shows a pair that keeps the board winnable. Once you have gone your own way, it shows any pair that fits. Then you are on your own!</p>''')
    page('Scoring', f'''{rows((('Each tile of the board','20'),('Each second under 20 minutes','1'),('Each hint','&minus;20'),('Each time you mix the tiles','&minus;300')),'dots')}<p>Clear the Default board with its 144 tiles in 12:34, without help, and you score 2880 + 446 = 3326 points.</p>{scr('scores-ten','mid')}
<h2>High scores</h2><p>Each board has its own list of ten. After a win you choose whether to save your score. The cartridge remembers 38 scores in all, even when the power is off. With a GameDrive they are also kept on its memory card, in the file JAGJONGG.SAV.</p><p><b>IMPORTANT:</b> Do not switch off while the screen says &ldquo;Saving to the cartridge&rdquo; or &ldquo;Saving to the card&rdquo;. On a MiSTer, open the core&rsquo;s menu once before switching off.</p>''')
    page('Two players', f'''{scr('two-players','r')}<p>One board, two players, no mercy. Plug in a controller each or share one, and take turns, one pair each.</p><p>Between turns the board is covered. No peeking, no planning on the other player&rsquo;s time.</p>
<h2>The clock</h2><p>Only the time you need for your turns counts. A turn lasts 30 seconds unless you set it to anything from 10 to 120. No pair when the time is up? You lose the turn.</p><h2>No pair left?</h2><p>The tiles are mixed and the game goes on.</p><h2>The winner</h2><p>When the board is empty, the player with the lower average time per turn wins.</p>{scr('two-players-won','mid low')}''')
    page('Boards', f'''{scr('layouts','r')}<p>Press <kbd>8</kbd> to see all 71 boards, twelve to a page. Move to one and press <kbd>B</kbd> to play it.</p><p>The words &ldquo;Then:&rdquo; at the top set what comes after it: the same board, the next one or a random one.</p><h2>Some to try</h2>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:.1in;text-align:center;clear:both;font-weight:700;font-size:7.6pt">{''.join(f'<div><div style="filter:grayscale(1)">{s.replace("<svg ","<svg style=width:100%;height:.72in ")}</div>{n}<br><span style="font-weight:500">{c} tiles</span></div>' for n,c,s in PICK)}</div>''')
    page('Options', f'''<p>Press OPTION. Click a line to change it. The cartridge remembers your choices.</p>{rows((('Music, Tune','Four tunes, or all in turn.'),('Sound effects','On or off.'),('Default board','The one you start with.'),('New game deals','Same board, next board or random.'),('Tiles','Default, Classic, Traditional or Imperial Jade.'),('Background','Green felt, jaguar coat, ember, twilight, night sky or 16 plain colors.'),('Seen from','The corner you look from.'),('Magnifier','On or off.'),('Clock and high scores','Switch it off for a game without hurry.'),('Pointer speed','Three speeds.'),('Two players: a turn','10 to 120 seconds.')),'b')}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:.12in">{scr('tiles-1')}{scr('tiles-3')}</div>''')
    page('Hints &amp; tips', '''<ul><li>High stacks and long rows hide the most tiles. Take them down first.</li><li>Three of a kind are free? Stop and think. The fourth may lie under one of them.</li><li>All four are free? Take them all. They cannot help you any more.</li><li>Don&rsquo;t match two tiles just because you can. Ask what each one sets free.</li>
<li>Turn the board with <kbd>5</kbd> before a big decision. Some tiles are easier to see from the other side.</li><li>Press <kbd>#</kbd> to walk the pointer through all free tiles.</li><li>Playing for points? Fifteen hints cost as much as mixing the tiles once.</li><li>In a game for two, take the easy pairs fast. Slow, clever moves lose.</li><li>Some boards look small and friendly. They are not.</li></ul>
<h2>Trouble?</h2><p><b>Mouse does nothing:</b> move it a little, and check the port setting on a MiSTer.</p><p><b>No picture:</b> your flash cartridge or emulator must take games of 4 megabytes.</p><p><b>Found a bug?</b> Tell us at github.com/dowdle/jagjongg. The source code is there, too.</p>''')
    page('Credits', rows([(a, c + '.') for a, c in CREDITS], 'b') + f'<h2>License</h2><p class="fine">{LEGAL}</p>')
    page('My best games', '<table class="score"><tr><th>Board</th><th style="width:.8in">Score</th><th style="width:.7in">Time</th></tr>' + '<tr><td></td><td></td><td></td></tr>' * 18 + '</table>')
    page('Notes', '<div class="lines">' + '<div></div>' * 18 + '</div>', False)
    pages[0] = f'<section>{im("shadow","mark")}<h1>Contents</h1><div class="toc">' + ''.join(f'<div>{t}<i></i>{n}</div>' for t, n in toc) + '</div><footer>1</footer></section>'
    front = f'''<section class="cover">{im('turtle','turtle')}{im('logo','logo')}<div class="bar"><span>GAME<br>MANUAL</span><span>FOR THE 64-BIT<br>ATARI JAGUAR</span></div></section>
<section class="fine"><h2>Read before playing</h2><p>{FLASH}</p><p>Sit well back from the screen, play in a lit room and take a break every hour. The PAUSE button is there for you, and so is the turtle.</p>
<h2>Handling your cartridge</h2><ul><li>Switch the Jaguar off before you insert or remove the cartridge.</li><li>Do not switch off while the game is saving.</li><li>Do not touch the contacts, and keep them clean and dry.</li><li>Keep the cartridge away from heat, water and direct sunlight.</li></ul>
<h2>About this game</h2><p>{LEGAL}</p><p>Version 1.1, December 2026.</p></section>'''
    back = f'<section class="back">{im("logo","logo")}{im("turtle","turtle")}<p style="font-size:10pt"><b>71 boards. 144 tiles. One very patient turtle.</b></p><p>For one or two players<br>Controller or Atari ST mouse<br>Saves high scores and options</p><p class="fine" style="margin-top:.4in;color:#999">Free software, GNU GPL version 2 or later. Not made or endorsed by Atari.</p></section>'
    assert (len(pages) + 3) % 4 == 0, len(pages) + 3
    return css, front + ''.join(pages) + back


PICK = [x for x in boards() if x[0] in ('Default', 'Bat', 'Bug', 'Castle', 'Alien', 'Balance', 'Arrow', 'Altar', 'Atlantis', 'Aztec', 'Arena', '4 Winds')]
for name, title, f in (('jagjongg-instructions', 'JagJongg: Instructions', instructions), ('jagjongg-manual', 'JagJongg: Game Manual', booklet)):
    css, body = f()
    (HERE / f'{name}.html').write_text(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{css}</style><body>{body}</body></html>')
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={OUT}/{name}.pdf',
                    f'file://{HERE}/{name}.html'], check=True, capture_output=True, timeout=100)
