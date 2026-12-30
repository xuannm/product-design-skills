// Reads the variables that belong to a Figma file, with all modes, and changes nothing. Run it with the tool that runs plugin code in a file
// (such as use_figma). Save what comes back as JSON for: python token_bridge.py read variables.json --out tokens.json
// One answer of such a tool holds about 64 000 bytes. If `next` is not null, run it again with START = next, save that answer in a second file
// and give all files to token_bridge.py together. Variables of a library that this file only uses are not in it: read the library file itself.
const START = 0;
const BYTES = 45000;
const list = await figma.variables.getLocalVariablesAsync(), sets = await figma.variables.getLocalVariableCollectionsAsync();
const variableCollections = {}, variables = {};
for (const c of sets) variableCollections[c.id] = { name: c.name, modes: c.modes.map(m => ({ modeId: m.modeId, name: m.name })), defaultModeId: c.defaultModeId };
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
let used = size(variableCollections), next = null;
for (let i = START; i < list.length; i++) {
  const v = list[i];
  // Name each field: a variable copied as a whole comes out empty.
  const r = { name: v.name, resolvedType: v.resolvedType, variableCollectionId: v.variableCollectionId, valuesByMode: v.valuesByMode, scopes: v.scopes, codeSyntax: v.codeSyntax, description: v.description, hiddenFromPublishing: v.hiddenFromPublishing, remote: v.remote };
  if (!Object.keys(r.codeSyntax || {}).length) delete r.codeSyntax;
  for (const k of ["description", "hiddenFromPublishing", "remote"]) if (!r[k]) delete r[k];
  used += size(r) + v.id.length + 4;
  if (i > START && used > BYTES) { next = i; break; }
  variables[v.id] = r;
}
return { meta: { variables, variableCollections }, total: list.length, next };
