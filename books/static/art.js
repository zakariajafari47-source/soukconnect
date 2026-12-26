const shapes = {
  heart: "M12 21 3 12C-3 4 7-1 12 6 17-1 27 4 21 12Z",
  search: "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
  pin: "M12 22Q4 13 4 9a8 8 0 1 1 16 0q0 4-8 13M15 9a3 3 0 1 1-6 0 3 3 0 1 1 6 0",
  plus: "M12 4v16M4 12h16",
  user: "M16 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0M4 21a8 7 0 1 1 16 0",
  globe:
    "M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M2 12h20M12 2Q4 12 12 22 20 12 12 2",
  arrow: "M3 12h17m-6-6 6 6-6 6",
  bell: "M3 18h18l-2-4V9a7 7 0 1 0-14 0v5ZM10 21h4",
  chat: "M3 20V4h18v13H8ZM8 9h8m-8 4h5",
  menu: "M3 6h18M3 12h18M3 18h18",
  time: "M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 6v6l4 2",
  book: "M12 6Q6 3 2 4v14q5-1 10 2 5-3 10-2V4Q17 3 12 6v14",
};
export function icon(name) {
  return (
    '<svg class="ico ' +
    name +
    '" aria-hidden="true" viewBox="0 0 24 24"><path d="' +
    shapes[name] +
    '"/></svg>'
  );
}
const colors = [
  ["#154a53", "#f3c478", "#cb6844"],
  ["#e6a039", "#542517", "#b93823"],
  ["#fbedd3", "#234369", "#91bed0"],
  ["#faf6ec", "#91601f", "#d1aa60"],
  ["#813432", "#fff0be", "#111f30"],
  ["#da6337", "#341e23", "#702216"],
  ["#182844", "#ead3a8", "#44768f"],
  ["#9c3421", "#fff2ce", "#e2aa62"],
  ["#549d93", "#fff3cc", "#d36442"],
  ["#20427b", "#fff", "#b64134"],
  ["#2a4d45", "#f7d283", "#d07944"],
  ["#8f4f67", "#f9deb6", "#172339"],
];
const scenes = [
  '<path d="M14 220v-60q0-32 56-57 56 25 56 57v60" fill="currentColor"/><path d="M40 215v-48q0-18 30-32 30 14 30 32v48"/><path d="M0 181h23v-39h10v40h15v-15h10v42h45v-79h7l4-20 5 20h5v40h20v42H0"/>',
  '<circle cx="70" cy="143" r="34" fill="#f7da7c"/><path d="M0 178 44 121 96 178l27-35 22 24v48H0"/><path fill="currentColor" d="M0 177Q53 152 140 189v39H0"/>',
  '<circle cx="70" cy="211" r="59"/><path fill="#608358" d="m58 150 8-31h10l10 31Z"/><path fill="#edb249" d="m53 107 8 1 2-8 6 4 7-5 2 6 7-1-6 15H62ZM76 120l39-8-2 7z"/><path fill="none" stroke="currentColor" d="m31 120 4 9 8-12-12 8 10 2m57-34 7-9-1 11-7-9 12 4"/>',
  Array.from(
    { length: 140 },
    (_, i) =>
      '<circle cx="' +
      (13 + (i % 14) * 8.8) +
      '" cy="' +
      (115 + Math.floor(i / 14) * 8) +
      '" r="' +
      ((i % 4) + 1) * 0.54 +
      '"/>',
  ).join(""),
  '<path d="M0 215V103q28 21 61 27-65 41 75 15L77 164Q-3 179 140 191v24Z"/><path d="M62 122V87l-22 30Z" fill="currentColor"/>',
  '<circle cx="85" cy="142" r="41" fill="#f8ba60"/><path d="M0 143Q90 189 140 136V220H0"/><path d="M0 180Q42 145 140 196V220H0" fill="currentColor"/>',
  '<circle cx="70" cy="150" r="46"/><ellipse cx="70" cy="150" rx="75" ry="14" fill="none" stroke="currentColor" stroke-width="5" transform="rotate(-23 70 150)"/>',
];
export function cover(b, escape) {
  if (b.images.length)
    return (
      '<img loading="lazy" alt="' +
      escape(b.title) +
      '" src="/photos/' +
      b.images[0] +
      '">'
    );
  let n = (b.cover || b.id) - 1,
    [bg, ink, accent] = colors[n % colors.length];
  return `<div class="cover"><svg viewBox="0 0 140 210" preserveAspectRatio="none" aria-hidden="true"><rect width="140" height="210" fill="${bg}"/><g fill="${accent}" color="${ink}">${scenes[n % scenes.length]}</g><rect x="5" y="5" width="130" height="200" fill="none" stroke="${ink}" opacity=".45"/></svg><div class="ink i${n % colors.length}" dir="auto"><small>${escape(b.author)}</small><strong>${escape(b.title)}</strong></div></div>`;
}
