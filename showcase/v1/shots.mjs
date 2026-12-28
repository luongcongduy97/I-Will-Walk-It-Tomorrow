// The timeline. Everything is counted in bars of the music: 3/4 at 120 bpm, so one bar is exactly 1.5 s (90 frames) and every cut lands on a downbeat.
export const W = 1920, H = 1080, FPS = 60, BAR = 1.5;
// cut: how this shot arrives. 'cut' | 'roll' (a snowball rolls across and leaves the next shot behind it) | 'dark' (a lantern goes out, another is lit)
// words: caption lines. Each word lands like a footprint. at / to are in bars from the start of the shot.
export const SHOTS = [
  { id: 'T00', bars: 2, cut: 'cut', what: 'Thumbnail, alive: a huge snowball right behind the lamplighter' },
  { id: 'S01', bars: 3, cut: 'roll', words: [{ t: 'Three nights before Christmas,', at: .35 }, { t: 'every house is dark.', at: 1.1 }], what: 'The dark village under the moon' },
  { id: 'S02', bars: 3, cut: 'cut', words: [{ t: 'Light a lantern…', at: .3 }], what: 'The lamplighter reaches a door and the lantern catches' },
  { id: 'S03', bars: 2, cut: 'cut', words: [{ t: '…and a family finds its way home.', at: .1 }], what: 'The family runs in, shapes appear in the window' },
  { id: 'S04', bars: 2, cut: 'cut', words: [{ t: 'But midnight comes too fast.', at: .1 }], what: 'The church clock races to 11:58' },
  { id: 'S05', bars: 3, cut: 'cut', pos: 'top', words: [{ t: 'Too far? Borrow the walk', at: .1 }, { t: 'from tomorrow.', at: 1.1, hot: 1 }], what: 'A path is drawn to the far house, the price counts up' },
  { id: 'S06', bars: 3, cut: 'cut', words: [{ t: 'Tomorrow’s you walks it tonight.', at: .2 }], what: 'The pale figure runs over the open stream and lights it' },
  { id: 'S07', bars: 4, cut: 'dark', words: [{ t: 'Then tomorrow comes.', at: .3, to: 2 }, { t: 'And it wants its steps back.', at: 2.05, hot: 1 }], what: 'Numbered footprints, a snowball waiting, the countdown' },
  { id: 'S08', bars: 3, cut: 'cut', words: [{ t: 'Walk every step.', at: .1 }, { t: 'In order.', at: 1.1 }], what: 'Step by step with the ball behind' },
  { id: 'S09', bars: 2, cut: 'cut', words: [{ t: 'It never stops growing.', at: .1 }], what: 'The ball swallows footprints and whatever is in its way' },
  { id: 'S10', bars: 3, cut: 'cut', words: [{ t: 'Don’t look back.', at: .1, to: 1.3, hot: 1 }], what: 'Bowled over' },
  { id: 'S11', bars: 2, cut: 'cut', words: [{ t: 'Too slow, and a home goes dark.', at: .05 }], what: 'The ball hits the house, the lantern dies' },
  { id: 'S13', bars: 3, cut: 'cut', words: [{ t: 'Borrow too much…', at: .1 }, { t: 'and Christmas gets out of hand.', at: 1.1, hot: 1 }], what: 'Six balls at once on Christmas morning' },
  { id: 'S12', bars: 3, cut: 'cut', words: [{ t: 'Pay it all back…', at: .05, to: 1 }, { t: 'and it bursts into light.', at: 1.05, warm: 1 }], what: 'The last step, the ball bursts' },
  { id: 'S14', bars: 4, cut: 'dark', words: [{ t: 'And someone is already out there…', at: 1.1 }], what: 'The first scene of the game: a stranger lights your lantern' },
  { id: 'S15', bars: 4, cut: 'roll', end: true, what: 'Title over the lit village' },
];
let b = 0; for (const s of SHOTS) { s.b0 = b; s.t0 = b * BAR; s.dur = s.bars * BAR; b += s.bars; }
export const BARS = b, TOTAL = b * BAR;
export const HANDLE = 24;   // extra frames recorded after every shot, for the transitions that overlap
