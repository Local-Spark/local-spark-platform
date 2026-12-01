function executeProgressionV1(config, build) {
  const fail = () => { throw new Error('MOTION_VIDEO_PROGRESSION_NOT_EXECUTED'); };
  const base = window.MotionV1, staggered = new Map(), timelines = [];
  const api = Object.freeze({ ...base,
    stagger(tracks, step) {
      const result = base.stagger(tracks, step);
      if (tracks.length >= 2 && step === config.step_ms) {
        for (const track of result) staggered.set(track.id, JSON.stringify(track));
      }
      return result;
    },
    timeline(tracks) {
      const timeline = base.timeline(tracks);
      const record = {ids: tracks.filter(t => staggered.get(t.id) === JSON.stringify(t)).map(t => t.id), time: null};
      timelines.push(record);
      return Object.freeze({seek(ms) { timeline.seek(ms); record.time = ms; }});
    }
  });
  build(api);
  const prior = window.seek;
  window.seek = async function(ms) {
    await prior(ms);
    const scene = config.scenes.find(s => s.start_ms <= ms && ms < s.end_ms);
    if (!scene) return;
    const words = scene.ids.reduce((sum, id) => {
      const node = document.getElementById(id);
      if (!node) fail();
      return sum + node.textContent.trim().split(/\s+/).filter(Boolean).length;
    }, 0);
    if (words > 1) {
      const executed = new Set(timelines.filter(t => t.time === ms).flatMap(t => t.ids));
      if (scene.ids.length < 2 || !scene.ids.every(id => executed.has(id))) fail();
    }
  };
}
