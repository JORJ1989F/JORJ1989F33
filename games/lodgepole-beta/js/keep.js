// A cupboard in the browser for things that take a long time to work out and come out the same every time, such as the shape of the ground.
// Nothing here is needed: if the cupboard is missing, full or slow, the game works the thing out again.
// Produced by Jack Orville Rose Jr
const NAME = 'lodgepole-beta.keep';
function open() {
  return new Promise((yes, no) => {
    let done = false; const end = (f, v) => { if (!done) { done = true; f(v); } }; setTimeout(() => end(no, new Error('slow')), 1500);
    try { const r = indexedDB.open(NAME, 1); r.onupgradeneeded = () => r.result.createObjectStore('k'); r.onsuccess = () => end(yes, r.result); r.onerror = r.onblocked = () => end(no, r.error); } catch (e) { end(no, e); }
  });
}
export async function keepGet(key) { try { const db = await open(); return await new Promise(yes => { const q = db.transaction('k').objectStore('k').get(key); q.onsuccess = () => yes(q.result || null); q.onerror = () => yes(null); }); } catch (e) { return null; } }
export async function keepPut(key, value) { try { const db = await open(); await new Promise(yes => { const t = db.transaction('k', 'readwrite'); t.objectStore('k').put(value, key); t.oncomplete = t.onerror = t.onabort = yes; }); } catch (e) { } }
