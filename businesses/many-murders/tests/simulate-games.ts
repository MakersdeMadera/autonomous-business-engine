import * as B from "/home/user/social-game-platform/src/content/blackwood-manor";
import * as O from "/home/user/social-game-platform/src/content/omerta";
import * as M from "/home/user/social-game-platform/src/content/midnight-count";
import { openPhase, tick, confirmInfoShared, allAccusationsLocked, redistributeOnDropout, performAction } from "/home/user/social-game-platform/src/lib/engine/engine";
import { computeResults } from "/home/user/social-game-platform/src/lib/engine/scoring";
import { emptyEngineState } from "/home/user/social-game-platform/src/lib/engine/types";
import type { GameDefinition } from "/home/user/social-game-platform/src/lib/engine/types";

const defs: GameDefinition[] = [B, O, M].map((m: any) => Object.values(m).find((v: any) => v && v.characters && v.phases) as GameDefinition);
const issues: string[] = [];
const say = (g: string, m: string) => { const s = `[${g}] ${m}`; if (!issues.includes(s)) issues.push(s); };

function l10nCheck(g: string, node: any, path: string) {
  if (node && typeof node === "object") {
    const keys = Object.keys(node);
    if (keys.includes("en") || keys.includes("es")) {
      if (typeof node.en === "string" || typeof node.es === "string") {
        for (const l of ["en", "es"]) if (!node[l] || !String(node[l]).trim()) say(g, `missing ${l} text at ${path}`);
        if (node.en && node.es && node.en === node.es && node.en.length > 25) say(g, `same text in en and es at ${path}`);
        return;
      }
    }
    for (const k of keys) l10nCheck(g, node[k], `${path}.${k}`);
  }
}

for (const def of defs) {
  const g = def.slug;
  l10nCheck(g, def, "def");
  const charIds = new Set(def.characters.map((c) => c.id));
  const infoIds = new Set(def.info.map((i) => i.id));
  const phaseIds = new Set(def.phases.map((p) => p.id));
  for (const i of def.info) {
    if (!charIds.has(i.characterId)) say(g, `info ${i.id} belongs to unknown character`);
    if (!phaseIds.has(i.phaseId)) say(g, `info ${i.id} unknown phase`);
    for (const r of i.requires) if (!infoIds.has(r)) say(g, `info ${i.id} requires unknown ${r}`);
  }
  for (const c of def.characters) for (const a of c.actionIds) if (!def.actions.find((x) => x.id === a)) say(g, `character ${c.id} has unknown action ${a}`);
  for (const q of def.accusation.questions) {
    if (!q.options.find((o) => o.id === q.correctOptionId)) say(g, `question ${q.id} correct option missing`);
  }
  const core = def.characters.filter((c) => c.core), opt = def.characters.filter((c) => !c.core);
  if (core.length !== def.minPlayers) say(g, `core characters ${core.length} != minPlayers ${def.minPlayers}`);
  if (def.characters.length !== def.maxPlayers) say(g, `characters ${def.characters.length} != maxPlayers ${def.maxPlayers}`);
  const hostOk = def.characters.filter((c) => c.hostEligible).length;
  const hidden = def.reveal.hiddenRoleCharacterIds;
  for (const h of hidden) if (def.characters.find((c) => c.id === h)?.hostEligible) say(g, `hidden role ${h} is host eligible`);
  for (const h of hidden) if (!def.characters.find((c) => c.id === h)?.core) say(g, `hidden role ${h} is an optional character`);
  console.log(`${g}: ${def.characters.length} chars (${core.length} core, ${hostOk} host-eligible), ${def.phases.length} phases, ${def.info.length} info (${def.info.filter(i=>i.critical).length} critical), ${def.triggers.length} triggers, ${def.actions.length} actions, ${def.accusation.questions.length} questions, menu ${def.partyPlan?.menu?.length ?? 0}`);
  const optCritical = def.info.filter((i) => i.critical && opt.some((c) => c.id === i.characterId));
  if (optCritical.length) say(g, `optional characters hold critical info: ${optCritical.map((i) => i.id).join(", ")}`);
  const dependsOnOpt = def.info.filter((i) => i.requires.some((r) => opt.some((c) => c.id === def.info.find((x) => x.id === r)?.characterId)));
  if (dependsOnOpt.length) say(g, `info that requires an optional character's info: ${dependsOnOpt.map((i) => i.id).join(", ")}`);
  for (const t of def.triggers) for (const e of t.effects) if (e.kind === "private-message" && opt.some((c) => c.id === e.toCharacterId)) {/* fine */}
  for (const t of def.triggers) for (const e of t.effects) if (e.kind === "private-message" && !charIds.has(e.toCharacterId)) say(g, `trigger ${t.id} messages unknown character`);

  // simulate
  for (let n = def.minPlayers; n <= def.maxPlayers; n++) {
    for (const dropout of [null, ...core.map((c) => c.id)]) {
      for (const dropPhaseIdx of dropout ? [1, 2] : [0]) {
        const playing = new Set([...core, ...opt.slice(0, n - core.length)].map((c) => c.id));
        let st = emptyEngineState();
        const got: Record<string, string[]> = {};
        const rehomed = new Set<string>(); const sharedBefore = new Set<string>();
        let now = new Date("2026-12-20T20:00:00Z");
        const apply = (o: any) => { st = o.state; for (const d of o.deliveries) { if (playing.has(d.characterId)) (got[d.characterId] ||= []).push(d.refId ?? d.kind); } };
        const phases = [...def.phases].sort((a, b) => a.order - b.order);
        try {
          phases.forEach((p, idx) => {
            apply(openPhase(def, st, p.id, now));
            if (dropout && idx === dropPhaseIdx && playing.has(dropout)) {
              playing.delete(dropout); for (const id of Object.keys(st.infoStatus)) if (st.infoStatus[id]==='confirmed-shared') sharedBefore.add(id);
              const moves = redistributeOnDropout(def, st, dropout, [...playing]);
              for (const m of moves) {
                rehomed.add(m.infoId);
                const info = def.info.find((i) => i.id === m.infoId)!;
                const ip = def.phases.find((x) => x.id === info.phaseId)!;
                if (ip.order > p.order) say(g, `dropout of ${dropout} in ${p.id}: clue ${m.infoId} meant for later phase ${ip.id} is handed over at once`);
                if (!playing.has(m.toCharacterId)) say(g, `dropout: clue ${m.infoId} re-homed to a non-player`);
                if (def.reveal.hiddenRoleCharacterIds.includes(dropout)) {/* noted below */}
              }
            }
            now = new Date(now.getTime() + 40 * 60000);
            apply(tick(def, st, now));
            // players use each action once
            for (const c of def.characters) if (playing.has(c.id)) for (const a of c.actionIds) { const r = performAction(def, st, c.id, a, [...playing].find((x) => x !== c.id) ?? null); if (!r.error) apply(r.output); }
            for (const id of Object.keys(st.infoStatus)) if (st.infoStatus[id] === "delivered" && playing.has(def.info.find((i) => i.id === id)!.characterId)) apply(confirmInfoShared(def, st, id));
            if (p.kind === "accusation") apply(allAccusationsLocked(def, st));
          });
        } catch (e: any) { say(g, `crash n=${n} dropout=${dropout}: ${e.message}`); }
        // every critical info must have reached a current player
        for (const i of def.info.filter((x) => x.critical)) {
          const holderPlaying = playing.has(i.characterId) && (got[i.characterId] || []).includes(i.id);
          if (!holderPlaying && !rehomed.has(i.id) && !sharedBefore.has(i.id)) say(g, `${dropout ? `dropout=${dropout}` : `n=${n}`}: critical clue ${i.id} (holder ${i.characterId}) never reaches any player`);
        }
        const undelivered = def.info.filter((i) => !st.infoStatus[i.id]);
        if (!dropout && undelivered.length) say(g, `n=${n}: info never released: ${undelivered.map((i) => i.id).join(", ")}`);
        if (!dropout) {
          const inputs = [...playing].map((id, k) => ({ participantId: "p" + k, characterId: id, displayName: "P" + k, answers: Object.fromEntries(def.accusation.questions.map((q) => [q.id, k % 2 ? q.correctOptionId : q.options[0].id])), objectivesDone: [] }));
          try { const r = computeResults(def, inputs as any); if (r.players.length !== playing.size) say(g, "results size mismatch"); } catch (e: any) { say(g, `scoring crash n=${n}: ${e.message}`); }
          const opts = def.accusation.questions[0].options.map((o) => o.id);
          const unplayed = def.characters.filter((c) => !playing.has(c.id)).map((c) => c.id).filter((id) => opts.includes(id));
          if (unplayed.length) say(g, `n=${n}: accusation list in the definition includes unplayed characters ${unplayed.join(", ")} (app is said to filter these)`);
        }
        if (dropout && def.reveal.hiddenRoleCharacterIds.includes(dropout)) say(g, `the culprit/hidden role (${dropout}) can drop out mid-game; no special handling in the engine`);
      }
    }
  }
}
console.log("\nISSUES (" + issues.length + "):\n" + issues.join("\n"));
