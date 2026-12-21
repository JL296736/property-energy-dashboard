# -*- coding: utf-8 -*-
"""核心 JS：路由、壳、导航、图表库、演示控制台"""

JS_CORE = r"""
const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
const fmt = n => Number(n).toLocaleString('en-US');
const num = (n, d) => Number(n).toFixed(d === undefined ? 1 : d);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

/* ---------- 时间 ---------- */
function tickClock() {
  const d = new Date();
  const p = n => String(n).padStart(2, '0');
  const c = $('#clock'), dt = $('#date');
  if (c) c.textContent = p(d.getHours()) + ':' + p(d.getMinutes()) + ':' + p(d.getSeconds());
  if (dt) dt.textContent = d.getFullYear() + '年' + (d.getMonth() + 1) + '月' + d.getDate() + '日 星期' + '日一二三四五六'[d.getDay()];
}
setInterval(tickClock, 1000);

/* ---------- 视图注册 ---------- */
const V = {};            // key -> {module, title, group, kpis, body, init}
const ORDER = [];        // 视图顺序（用于面包屑与返回）

function reg(key, def) { V[key] = Object.assign({key}, def); ORDER.push(key); }

function activeModule() {
  const v = V[state.view];
  return v ? v.module : null;
}

/* ---------- 状态 ---------- */
const state = {
  view: 'index',
  role: '管理员',
  demo: false,
  scene: null,
  fireFloor: '3F',
  cctvLayout: 4,
  chain: [],
};

/* ---------- 壳 ---------- */
function groupOf(modKey) {
  const m = MODULES.find(x => x.key === modKey);
  return m ? m.group : '';
}

function buildMenu() {
  const cur = V[state.view];
  const nowGroup = cur ? cur.group : '总控中心';
  return MENU.map(([k, n]) => {
    const on = (k === 'overview' && nowGroup === '总控中心') || (k !== 'overview' && groupOf(cur ? cur.module : '') === n);
    return '<a class="' + (on ? 'on' : '') + '" onclick="goMenu(\'' + k + '\')">' + n + '</a>';
  }).join('');
}

function goMenu(k) {
  if (k === 'overview') return go('index');
  if (k === 'plat') return go('plat-device');
  const m = MODULES.find(x => x.group === k);
  if (m) return go(m.subs[0][0]);
  go('index');
}

function buildTabs() {
  const cur = V[state.view];
  if (!cur || !cur.module) return '';
  const m = MODULES.find(x => x.key === cur.module);
  if (!m) return '';
  const tabs = m.subs.map(([k, n]) =>
    '<span class="cat-tab' + (k === cur.key ? ' on' : '') + '" onclick="go(\'' + k + '\')">' + n + '</span>').join('');
  return '<nav class="cat-tabs">' + tabs +
    '<span class="cat-crumb">' + m.group + ' · <b>' + m.name + '</b></span></nav>';
}

function buildKPI(list) {
  if (!list || !list.length) return '';
  return '<div class="top-bar2">' + list.map(k => {
    const d = typeof k === 'string' ? KPI[k] : k;
    if (!d) return '';
    return '<div class="stat" style="--ac:' + (d.ac || '#00d4ff') + '">' +
      '<div class="t">' + d.t + '</div>' +
      '<div class="v">' + d.v + (d.u ? '<small>' + d.u + '</small>' : '') + '</div>' +
      '<div class="d ' + (d.dn || '') + '">' + (d.d || '') + '</div></div>';
  }).join('') + '</div>';
}

function buildNav() {
  const cur = activeModule();
  const items = MODULES.map(m => {
    const st = MOD_STATUS.find(x => x[0] === m.key);
    const on = m.key === cur;
    const alerting = st && st[5] ? ' alerting' : '';
    const cnt = st ? st[2] + ' 台' : '';
    const badge = (st && st[5]) ? '<span class="nav-badge">' + (st[4] === '1' ? '1' : '1') + '</span>' : '';
    return '<div class="nav-item' + (on ? ' active' : '') + alerting + '" onclick="go(\'' + m.subs[0][0] + '\')">' +
      badge +
      '<div class="nav-ico"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" ' +
      'stroke-linecap="round" stroke-linejoin="round">' + (ICONS[m.icon] || '') + '</svg></div>' +
      '<span class="nav-name">' + m.name + '</span>' +
      '<span class="nav-count">' + cnt + '</span></div>';
  }).join('');
  return '<footer class="bottom">' +
    '<div class="bottom-hint">' + (cur ? '当前模块 · <b>' + (MODULES.find(m => m.key === cur) || {}).name + '</b>' : '总控中心 · 九模块总览') +
    '　｜　点底部模块进入专题，点 Logo 回到总览　｜　<b class="lk" onclick="resetLayout()">长按面板可拖动换位 · 复位本页布局</b>　｜　演示数据，不接真实设备</div>' +
    '<div class="bottom-nav" style="grid-template-columns:repeat(' + MODULES.length + ',minmax(0,1fr))">' + items + '</div>' +
    '</footer>';
}

function shell() {
  const cur = V[state.view] || V.index;
  const body = document.getElementById('tpl-' + cur.key);
  const html = '<div id="screen">' +
    '<header class="top">' +
      '<div class="top-bar1">' +
        '<div class="brand" onclick="go(\'index\')" title="返回总控首页">' +
          '<div class="logo"><svg viewBox="0 0 24 24"><path d="M13.2 2 5 13.4h5L10.8 22 19 10.6h-5L13.2 2z" fill="#00d4ff" opacity=".95"/></svg></div>' +
          '<div><div class="brand-name">易能控</div><div class="brand-sub">PROPERTY ENERGY & FACILITY</div></div>' +
        '</div>' +
        '<nav class="menu">' + buildMenu() + '</nav>' +
        '<div class="top-right"><div class="clock" id="clock">--:--:--</div><div class="date" id="date">----年--月--日</div>' +
          '<div class="weather"><span class="wchip">☀ 晴 24℃</span><span class="wchip">湿度 58%</span>' +
          '<span class="wchip">PM2.5 <b>32</b></span></div></div>' +
      '</div>' +
      buildTabs() +
      buildKPI(cur.kpis) +
    '</header>' +
    '<main class="middle" id="viewBody">' + (body ? body.innerHTML : '') + '</main>' +
    buildNav() +
    '</div>';
  document.getElementById('app').innerHTML = html;
  const screenEl = document.getElementById('screen');
  ['demoFab', 'demoPanel', 'toast'].forEach(id => {
    const n = document.getElementById(id);
    if (n && screenEl) screenEl.appendChild(n);
  });
  tickClock();
  try { applyLayout(); } catch (e) { }
  if (cur.init) { try { cur.init(); } catch (e) { console.warn(e); } }
  try { initCams(); } catch (e) { }
  try { countUpAll(); } catch (e) { }
  /* 动效兜底：窗口在后台时 CSS 动画可能冻结，900ms 后强制收尾，避免面板停在透明态 */
  clearTimeout(window.__animGuard);
  window.__animGuard = setTimeout(() => {
    $$('.middle .panel, .middle .tbl-body, .middle .online-list, .middle .rank-list, ' +
       '.middle .chain, .middle .devcards, .middle .share-donut svg, .middle .chart-wrap svg, ' +
       '.middle .camwrap svg').forEach(el => {
      if (getComputedStyle(el).opacity === '0') el.style.animation = 'none';
    });
  }, 900);
}

/* ---------- 路由 ---------- */
function go(key) {
  if (!V[key]) return;
  state.view = key;
  location.hash = '#/' + key;
}

function route() {
  const h = (location.hash || '#/index').replace('#/', '');
  state.view = V[h] ? h : 'index';
  shell();
}

window.addEventListener('hashchange', route);

/* ============================================================
   图表库（手写 SVG，随容器尺寸自适应）
   ============================================================ */
const SVGNS = 'http://www.w3.org/2000/svg';

function svgEl(tag, attrs, parent) {
  const e = document.createElementNS(SVGNS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
}

function box(id) {
  const b = document.getElementById(id);
  if (!b) return null;
  return { el: b, W: b.clientWidth || 320, H: b.clientHeight || 180 };
}

/* 折线 / 面积图 */
function drawLine(id, cfg) {
  const b = box(id); if (!b || !b.W) return;
  const { W, H } = b;
  const pad = { l: Math.max(30, W * 0.075), r: 12, t: 10, b: Math.max(22, H * 0.13) };
  const iw = W - pad.l - pad.r, ih = H - pad.t - pad.b;
  const labels = cfg.labels, series = cfg.series;
  let max = 0, min = 1e9;
  series.forEach(s => s.data.forEach(v => { max = Math.max(max, v); min = Math.min(min, v); }));
  if (cfg.max) max = cfg.max; else max = max * 1.12;
  if (cfg.min !== undefined) min = cfg.min; else min = Math.min(0, min);
  const hasBar = series.some(s => s.bar);
  const x = i => hasBar
    ? pad.l + iw * (i + 0.5) / labels.length
    : pad.l + iw * (labels.length <= 1 ? 0.5 : i / (labels.length - 1));
  const y = v => pad.t + ih * (1 - (v - min) / (max - min || 1));
  b.el.innerHTML = '';
  const svg = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, preserveAspectRatio: 'none' }, b.el);
  const fs = clamp(W * 0.021, 8, 12);

  // 网格 + 纵轴
  const ticks = 4;
  for (let i = 0; i <= ticks; i++) {
    const yy = pad.t + ih * i / ticks;
    svgEl('line', { x1: pad.l, y1: yy, x2: pad.l + iw, y2: yy, stroke: 'rgba(148,180,255,.12)', 'stroke-width': 1 }, svg);
    const val = max - (max - min) * i / ticks;
    const t = svgEl('text', { x: pad.l - 5, y: yy + fs * 0.35, 'text-anchor': 'end', fill: '#5a6b8c', 'font-size': fs - 1 }, svg);
    t.textContent = val >= 1000 ? (val / 1000).toFixed(0) + 'k' : val.toFixed(0);
  }
  // X 轴标签（稀疏）
  const step = Math.ceil(labels.length / 8);
  labels.forEach((l, i) => {
    if (i % step !== 0 && i !== labels.length - 1) return;
    const t = svgEl('text', { x: x(i), y: H - 5, 'text-anchor': 'middle', fill: '#5a6b8c', 'font-size': fs - 1 }, svg);
    t.textContent = l;
  });

  series.forEach((s, si) => {
    const pts = s.data.map((v, i) => x(i) + ',' + y(v)).join(' ');
    if (s.fill) {
      const area = 'M' + s.data.map((v, i) => x(i) + ',' + y(v)).join(' L ') + ' L ' + x(s.data.length - 1) + ',' + (pad.t + ih) + ' L ' + x(0) + ',' + (pad.t + ih) + ' Z';
      svgEl('path', { d: area, fill: s.color, opacity: 0.16 }, svg);
    }
    if (s.bar) {
      const barN = Math.max(1, series.filter(t => t.bar).length);
      const bi = series.slice(0, si).filter(t => t.bar).length;
      const bw = Math.max(3, iw / s.data.length * 0.5 / barN);
      s.data.forEach((v, i) => {
        const c0 = x(i) + (bi - (barN - 1) / 2) * (bw + 1.5);
        svgEl('rect', { x: c0 - bw / 2, y: y(v), width: bw, height: pad.t + ih - y(v), rx: 2, fill: s.color, opacity: 0.85 }, svg);
      });
    } else {
      svgEl('polyline', {
        points: pts, fill: 'none', stroke: s.color, 'stroke-width': s.width || 1.8,
        'stroke-dasharray': s.dash ? '4 3' : '', 'stroke-linejoin': 'round'
      }, svg);
    }
    // 末点标注
    if (s.endLabel) {
      const lx = x(s.data.length - 1), ly = y(s.data[s.data.length - 1]);
      svgEl('circle', { cx: lx, cy: ly, r: 2.6, fill: s.color }, svg);
      const t = svgEl('text', { x: lx - 4, y: ly - 7, 'text-anchor': 'end', fill: s.color, 'font-size': fs }, svg);
      t.textContent = s.endLabel;
    }
  });
  // 阈值线
  if (cfg.threshold) {
    const tv = Math.min(cfg.threshold.value, max);
    const ty = y(tv);
    svgEl('line', { x1: pad.l, y1: ty, x2: pad.l + iw, y2: ty, stroke: cfg.threshold.color || '#ff4d5e', 'stroke-width': 1.2, 'stroke-dasharray': '6 4' }, svg);
    // 末点标注与阈值标签接近时，阈值标签改放左端，避免叠字
    let labelLeft = false;
    if (cfg.threshold.label) {
      series.forEach(s => {
        const lv = s.data[s.data.length - 1];
        if (s.endLabel && Math.abs(lv - cfg.threshold.value) < (max - min) * 0.14) labelLeft = true;
      });
    }
    const tx = labelLeft ? pad.l + 2 : pad.l + iw - 2;
    const anchor = labelLeft ? 'start' : 'end';
    const t = svgEl('text', { x: tx, y: ty - 4, 'text-anchor': anchor, fill: cfg.threshold.color || '#ff4d5e', 'font-size': fs }, svg);
    t.textContent = cfg.threshold.label || '';
  }
}

/* 环形图 */
function drawDonut(id, items, opt) {
  const b = box(id); if (!b || !b.W) return;
  opt = opt || {};
  const { W, H } = b;
  const cx = W / 2, cy = H / 2;
  const R = Math.min(W, H) * 0.44, r = R * (opt.inner || 0.62);
  const total = items.reduce((s, it) => s + it[1], 0) || 1;
  b.el.innerHTML = '';
  const svg = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, preserveAspectRatio: 'xMidYMid meet' }, b.el);
  let a0 = -Math.PI / 2;
  const gap = items.length > 1 ? 0.02 : 0;
  items.forEach(it => {
    const span = Math.PI * 2 * (it[1] / total);
    const g = Math.min(gap, span * 0.32);
    const a1 = a0 + span;
    const p = (rad, ang) => [cx + rad * Math.cos(ang), cy + rad * Math.sin(ang)];
    const [x0, y0] = p(R, a0 + g), [x1, y1] = p(R, a1 - g);
    const [x2, y2] = p(r, a1 - g), [x3, y3] = p(r, a0 + g);
    const large = (a1 - g) - (a0 + g) > Math.PI ? 1 : 0;
    const d = 'M' + x0 + ',' + y0 + ' A' + R + ',' + R + ' 0 ' + large + ' 1 ' + x1 + ',' + y1 +
      ' L' + x2 + ',' + y2 + ' A' + r + ',' + r + ' 0 ' + large + ' 0 ' + x3 + ',' + y3 + ' Z';
    svgEl('path', { d, fill: it[2], opacity: 0.9 }, svg);
    a0 = a1;
  });
  const fs = clamp(W * 0.04, 8, 16);
  if (opt.center) {
    const t = svgEl('text', { x: cx, y: cy - 2, 'text-anchor': 'middle', fill: '#fff', 'font-size': fs + 3, 'font-family': 'Bahnschrift,DIN Alternate,sans-serif', 'font-weight': 600 }, svg);
    t.textContent = opt.center;
    if (opt.unit) {
      const u = svgEl('text', { x: cx, y: cy + fs + 4, 'text-anchor': 'middle', fill: '#7d93bd', 'font-size': fs - 2 }, svg);
      u.textContent = opt.unit;
    }
  }
}

/* 半圆仪表 */
function drawGauge(id, value, max, opt) {
  const b = box(id); if (!b || !b.W) return;
  opt = opt || {};
  const { W, H } = b;
  const cx = W / 2, cy = H * 0.9, R = Math.min(W * 0.42, H * 0.74);
  b.el.innerHTML = '';
  const svg = svgEl('svg', { viewBox: '0 0 ' + W + ' ' + H, preserveAspectRatio: 'xMidYMid meet' }, b.el);
  svgEl('path', { d: 'M' + (cx - R) + ',' + cy + ' A' + R + ',' + R + ' 0 0 1 ' + (cx + R) + ',' + cy, fill: 'none', stroke: 'rgba(148,180,255,.14)', 'stroke-width': 6 }, svg);
  const ratio = clamp(value / max, 0, 1);
  const ang = Math.PI * (1 + ratio);
  const ex = cx + R * Math.cos(ang), ey = cy + R * Math.sin(ang);
  svgEl('path', { d: 'M' + (cx - R) + ',' + cy + ' A' + R + ',' + R + ' 0 0 1 ' + ex + ',' + ey, fill: 'none', stroke: opt.color || '#00d4ff', 'stroke-width': 6, 'stroke-linecap': 'round' }, svg);
  const fs = clamp(W * 0.1, 9, 18);
  const t = svgEl('text', { x: cx, y: cy - R * 0.24, 'text-anchor': 'middle', fill: '#fff', 'font-size': fs, 'font-family': 'Bahnschrift,sans-serif', 'font-weight': 600 }, svg);
  t.textContent = value;
  const u = svgEl('text', { x: cx, y: cy - R * 0.24 + fs * 0.9, 'text-anchor': 'middle', fill: '#7d93bd', 'font-size': fs * 0.55 }, svg);
  u.textContent = opt.unit || '';
}

/* ---------- HTML 组件渲染 ---------- */
function rankHtml(items, unit) {
  return '<div class="rank-list">' + items.map((it, i) =>
    '<div class="rank-row"><span class="rank-idx' + (i === 0 ? ' topn' : '') + '">' + (i + 1) + '</span>' +
    '<span class="rank-name">' + it[0] + '</span>' +
    '<span class="rank-bar"><span class="rank-fill" style="width:' + Math.min(100, it[1] / items[0][1] * 100) + '%;background:linear-gradient(90deg,' + it[2] + ',' + it[2] + '99)"></span></span>' +
    '<span class="rank-val">' + fmt(it[1]) + (unit || '') + '</span></div>').join('') + '</div>';
}

function onlineHtml(items) {
  return '<div class="online-list">' + items.map(it =>
    '<div class="online-row"><span class="online-name">' + it[0] + '</span>' +
    '<span class="online-bar"><span class="online-fill" style="width:' + it[1] + '%;background:' + (it[2] || '#00d4ff') + '"></span></span>' +
    '<span class="online-val">' + it[1] + '%</span></div>').join('') + '</div>';
}

function legendHtml(items, total) {
  const sum = total || items.reduce((s, i) => s + i[1], 0);
  return '<div class="share-legend">' + items.map(it =>
    '<div class="sl-row"><span class="sl-dot" style="background:' + it[2] + '"></span>' +
    '<span class="sl-name">' + it[0] + '</span>' +
    '<span class="sl-val">' + (it[1] / sum * 100).toFixed(1) + '%</span></div>').join('') + '</div>';
}

function lvTag(lv) {
  const map = { '紧急': ['lv-1', '#ff4d5e'], '重要': ['lv-2', '#ffa940'], '一般': ['lv-3', '#00d4ff'] };
  const m = map[lv] || map['一般'];
  return '<span class="lv ' + m[0] + '">' + lv + '</span>';
}

function stTag(s) {
  const map = { '待确认': '#ff4d5e', '处理中': '#ffa940', '已确认': '#00d4ff', '已关闭': '#00e676', '已升级': '#ff4d5e' };
  return '<span class="st-dot" style="background:' + (map[s] || '#7d93bd') + '"></span>' + s;
}

/* ---------- 演示控制台 ---------- */
function demoInit() {
  const fab = document.createElement('div');
  fab.className = 'demo-fab';
  fab.id = 'demoFab';
  fab.textContent = '◈';
  fab.title = '演示控制台';
  document.body.appendChild(fab);

  const panel = document.createElement('div');
  panel.className = 'demo-panel';
  panel.id = 'demoPanel';
  panel.innerHTML = '<div class="demo-hd"><span class="t">演示控制台</span><span class="x" id="demoClose">✕</span></div>' +
    '<div class="demo-tip">选一个场景，页面按预设脚本响应。数据为演示数据。</div>' +
    '<div class="demo-list">' +
    SCENES.map(s => '<div class="demo-item" onclick="playScene(\'' + s[0] + '\')">' +
      '<span class="ic">▶</span><span class="nm">' + s[1] + '</span><span class="tm">' + s[3] + '</span></div>').join('') +
    '</div>' +
    '<div class="demo-ft"><span class="demo-btn" onclick="demoReset()">复位</span>' +
    '<span class="demo-btn go" onclick="go(\'fire-link\')">联动大屏</span></div>';
  document.body.appendChild(panel);
  fab.onclick = () => panel.classList.toggle('show');
  $('#demoClose').onclick = () => panel.classList.remove('show');
}

function toast(msg, ms) {
  let t = $('#toast');
  if (!t) { t = document.createElement('div'); t.className = 'toast'; t.id = 'toast'; (document.getElementById('screen') || document.body).appendChild(t); }
  t.textContent = msg;
  t.classList.add('show');
  clearTimeout(t._tm);
  t._tm = setTimeout(() => t.classList.remove('show'), ms || 2200);
}

/* ---------- 演示场景 ---------- */
const SCENE_MAP = {
 fire: { start: 'fire-link', end: 'fire-link' },
 lift: { start: 'lift', end: 'lift-alarm' },
 charger: { start: 'charger', end: 'charger' },
 water: { start: 'water', end: 'water' },
 door: { start: 'door', end: 'door' },
 cctv: { start: 'cctv', end: 'cctv' },
 demand: { start: 'energy', end: 'energy' },
 offline: { start: 'energy', end: 'energy' },
 parking: { start: 'parking', end: 'parking' },
 quality: { start: 'water-quality', end: 'water-quality' },
};

function playScene(key) {
  const s = SCENE_MAP[key];
  if (!s) return;
  state.scene = key;
  $('#demoPanel').classList.remove('show');
  toast('演示场景已触发：' + (SCENES.find(x => x[0] === key) || [])[1]);
  go(s.start);
  setTimeout(() => {
    if (key === 'fire') { startFireChain(); }
    else if (key === 'lift') { go('lift-alarm'); setTimeout(() => startLiftRescue(), 300); }
    else if (key === 'water') { setWaterGasAlarm(); }
    else if (key === 'quality') { setQualityAlarm(); }
    else if (key === 'charger') { setChargerAlarm(); }
    else if (key === 'door') { setDoorDuress(); }
    else if (key === 'cctv') { setCctvIntrude(); }
    else if (key === 'parking') { setParkingBlock(); }
  }, 500);
}

function demoReset() {
  state.scene = null;
  state.chain = [];
  state.chainLog = [];
  state.chainT = 0;
  Object.keys(DEMO_FLAGS).forEach(k => DEMO_FLAGS[k] = 0);
  toast('演示状态已复位');
  go('index');
}

const DEMO_FLAGS = { fire: 0, lift: 0, charger: 0, water: 0, door: 0, cctv: 0, quality: 0, parking: 0 };

/* ---------- 联动链条 ---------- */
function chainHtml(steps, stateArr) {
  return '<div class="chain">' + steps.map((s, i) => {
    const st = stateArr[i] || 'wait';
    const txt = st === 'ok' ? '✓ 已完成' : st === 'run' ? '执行中…' : st === 'bad' ? '✕ 失败' : '待执行';
    return (i ? '<span class="chain-arrow">→</span>' : '') +
      '<div class="chain-node ' + st + '"><span class="no">' + s[0] + '</span>' +
      '<span class="nm">' + s[1] + '</span><span class="it">' + txt + '</span></div>';
  }).join('') + '</div>';
}

function renderChain(target) {
  const el = document.getElementById(target);
  if (!el) return;
  const st = state.chain.length ? state.chain : CHAIN.map(() => 'wait');
  el.innerHTML = chainHtml(CHAIN, st);
  const log = document.getElementById('chainLog');
  if (log) {
    log.innerHTML = state.chainLog && state.chainLog.length ? state.chainLog.map(l =>
      '<div class="logline ' + l[2] + '"><span class="t">' + l[0] + '</span><span class="s">' + l[1] + '</span><span class="m">' + l[3] + '</span></div>').join('')
      : '<div class="logline"><span class="t">--:--</span><span class="s">系统</span><span class="m">等待触发。选择演示场景「火警全链条」开始。</span></div>';
  }
  try { if (typeof updateChainStat === 'function') updateChainStat(); } catch (e) { }
}

function startFireChain() {
  state.chain = CHAIN.map(() => 'wait');
  state.chainLog = [];
  DEMO_FLAGS.fire = 1;
  renderChain('chainBox');
  const t0 = Date.now();
  const steps = [
    [0, 'ok', '3F 东侧烟感报警确认，火警信号已锁定'],
    [1, 'ok', '全区域门禁释放，12 扇门已开启'],
    [2, 'ok', '6 台电梯迫降归首层，2# 客梯困人同步转救援'],
    [3, 'ok', '出入口道闸全抬杆，入口停止放行'],
    [4, 'ok', '10 台充电桩断电，充电区隔离'],
    [5, 'ok', '排烟风机启动，送风阀开至 100%'],
    [6, 'ok', '应急广播启动，疏散语音循环播报'],
    [7, 'ok', '调阅 3F 东侧及相邻点位视频，四宫格上墙'],
  ];
  let i = 0;
  const tick = () => {
    if (i >= steps.length) {
      state.chainDone = true;
      renderChain('chainBox');
      toast('联动完成：8/8 步，耗时 ' + ((Date.now() - t0) / 1000).toFixed(1) + ' 秒');
      return;
    }
    state.chain[steps[i][0]] = 'run';
    renderChain('chainBox');
    setTimeout(() => {
      state.chain[steps[i][0]] = steps[i][1];
      state.chainLog.push([
        new Date().toLocaleTimeString('zh-CN', { hour12: false }),
        CHAIN[steps[i][0]][1], 'ok', steps[i][2]
      ]);
      renderChain('chainBox');
      i++;
      state.chainT = (Date.now() - t0) / 1000;
      setTimeout(tick, 260);
    }, 700);
  };
  tick();
}

/* ---------- 场景标记 ---------- */
function setWaterGasAlarm() { DEMO_FLAGS.water = 1; const n = $('#gasVal'); if (n) n.textContent = '12.4'; toast('调节池 H₂S 12.4ppm 超限，强制排风已启动'); }
function setQualityAlarm() { DEMO_FLAGS.quality = 1; const n = $('#codVal'); if (n) n.textContent = '48'; toast('出水 COD 48mg/L，接近限值 50，已留样'); }
function setChargerAlarm() { DEMO_FLAGS.charger = 1; go('charger'); setTimeout(() => { const c = $('#chg-B1-03'); if (c) { c.classList.add('alarm'); c.querySelector('.st').textContent = '过温 78℃'; } }, 300); toast('B1-03 桩内温度 78℃，已断电'); }
function setDoorDuress() { DEMO_FLAGS.door = 1; toast('3F 东消防门胁迫码开门，静默报警已推送'); }
function setCctvIntrude() { DEMO_FLAGS.cctv = 1; const b = $('#vbox-1'); if (b) { b.classList.add('alarm'); b.innerHTML += '<div class="xhair"></div>'; } toast('北门周界越界，抓拍已生成'); }
function setParkingBlock() { DEMO_FLAGS.parking = 1; toast('桂A·5C6T2 黑名单，道闸已拦截'); }

function startLiftRescue() {
  const box = $('#rescue');
  if (!box) return;
  box.innerHTML = '<div class="pill bad">困人救援进行中 · 3 人 · 6F</div>';
  toast('2# 客梯困人：轿厢对讲已接通，物业与维保同步派单');
}

/* ---------- 通用：面板 ---------- */
function panel(title, body, extra, cls) {
  return '<div class="panel ' + (cls || '') + '"><div class="p-head">' +
    '<div class="p-title">' + title + '</div>' +
    (extra ? '<div class="p-extra">' + extra + '</div>' : '') +
    '</div><div class="p-body">' + body + '</div></div>';
}

/* ---------- 流式铺满：窗口变化后重绘图表 ---------- */
window.__screenScale = 1;
let rzTimer = null;
window.addEventListener('resize', () => {
  clearTimeout(rzTimer);
  rzTimer = setTimeout(() => {
    const cur = V[state.view];
    if (cur && cur.init) { try { cur.init(); } catch (e) { } }
    try { initCams(); } catch (e) { }
  }, 120);
});

/* ---------- 数值滚动 ---------- */
function countUpAll() {
  $$('.stat .v').forEach(el => {
    const node = el.firstChild;
    if (!node || node.nodeType !== 3) return;
    const raw = node.textContent.trim();
    if (/[\/:]/.test(raw) || !/^\d[\d,.]*$/.test(raw)) return;
    const target = parseFloat(raw.replace(/,/g, ''));
    if (!isFinite(target)) return;
    const dec = (raw.split('.')[1] || '').length;
    const useComma = raw.indexOf(',') >= 0;
    const t0 = performance.now(), dur = 880;
    const step = now => {
      const p = Math.min(1, (now - t0) / dur);
      const e = 1 - Math.pow(1 - p, 3);
      const v = target * e;
      let s = dec ? v.toFixed(dec) : String(Math.round(v));
      if (useComma) s = Number(s).toLocaleString('en-US');
      node.textContent = s;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
    // 兜底：后台窗口 / 无头浏览器会冻结 rAF，1s 后强制落到终值
    setTimeout(() => { if (node.isConnected) node.textContent = raw; }, 1000);
  });
}

/* ---------- 点击水波 ---------- */
document.addEventListener('pointerdown', e => {
  const t = e.target.closest('.mbtn,.tag,.pill,.devc,.nav-item,.menu a,.cat-tab,.act,.demo-item,.demo-btn,.stat');
  if (!t) return;
  const cs = getComputedStyle(t);
  if (cs.position === 'static') t.style.position = 'relative';
  if (cs.overflow === 'visible') t.style.overflow = 'hidden';
  const r = t.getBoundingClientRect();
  const sc = window.__screenScale || 1;
  const size = Math.max(r.width, r.height) * 1.15 / sc;
  const sp = document.createElement('span');
  sp.className = 'rp';
  sp.style.width = size + 'px';
  sp.style.height = size + 'px';
  sp.style.left = ((e.clientX - r.left) / sc - size / 2) + 'px';
  sp.style.top = ((e.clientY - r.top) / sc - size / 2) + 'px';
  t.appendChild(sp);
  setTimeout(() => sp.remove(), 560);
});

/* ---------- 布局：长按 0.35s 拖拽换位（localStorage 持久化） ---------- */
const LAYOUT_KEY = 'enengk_layout_v1';
let lPress = null, lHinted = false;

function layoutStore() {
  try { return JSON.parse(localStorage.getItem(LAYOUT_KEY)) || {}; } catch (e) { return {}; }
}
function layoutPersist(o) {
  try { localStorage.setItem(LAYOUT_KEY, JSON.stringify(o)); } catch (e) { }
}
function panelList() {
  const m = document.querySelector('.middle');
  return m ? $$('.col-left > .panel, .col-center > .panel, .col-right > .panel', m) : [];
}
function tagPanelKeys() {
  const seen = {};
  panelList().forEach(p => {
    if (p.dataset.pk) return;
    const t = ((p.querySelector('.p-title') || {}).textContent || '面板').trim();
    seen[t] = (seen[t] || 0) + 1;
    p.dataset.pk = t + '#' + seen[t];
  });
}
function applyLayout() {
  tagPanelKeys();
  const s = layoutStore()[state.view];
  if (!s) return;
  const map = {};
  panelList().forEach(p => { map[p.dataset.pk] = p; });
  [['left', '.col-left'], ['center', '.col-center'], ['right', '.col-right']].forEach(([k, sel]) => {
    const col = document.querySelector('.middle ' + sel);
    if (!col) return;
    (s[k] || []).forEach(pk => { if (map[pk]) col.appendChild(map[pk]); });
  });
  $$('.middle .panel').forEach(p => p.classList.add('layout-restored'));
}
function saveLayoutOrder() {
  tagPanelKeys();
  const o = layoutStore();
  const ids = sel => $$('.middle ' + sel + ' > .panel').map(p => p.dataset.pk);
  o[state.view] = { left: ids('.col-left'), center: ids('.col-center'), right: ids('.col-right') };
  layoutPersist(o);
}
function resetLayout() {
  const o = layoutStore();
  delete o[state.view];
  layoutPersist(o);
  toast('本页布局已复位（拖动记录已清除）');
  shell();
}
function swapPanels(a, b) {
  const pa = a.parentNode, pb = b.parentNode, mark = document.createElement('span');
  pa.insertBefore(mark, a);
  if (pa === pb) { pb.insertBefore(a, b); pb.insertBefore(b, mark); }
  else { pb.insertBefore(a, b); pa.insertBefore(b, mark); }
  if (mark.parentNode) mark.parentNode.removeChild(mark);
}
function beginPanelDrag(p, cx, cy) {
  if (lPress) lPress.t = null;
  p.style.animation = 'none';
  p.classList.add('dragging');
  document.body.classList.add('layout-drag');
  lPress = { p, sx: cx, sy: cy, dx: 0, dy: 0, target: null, dragging: true, sc: window.__screenScale || 1 };
  if (!lHinted) {
    lHinted = true;
    toast('已进入布局编辑：拖到其他面板上即可换位，松开自动保存');
  }
}
document.addEventListener('contextmenu', e => {
  if (e.target && e.target.closest && e.target.closest('.panel')) e.preventDefault();
}, true);
document.addEventListener('pointerdown', e => {
  if (lPress || e.button !== 0) return;
  if (!panelList().length) return;
  const p = e.target.closest && e.target.closest('.middle .panel');
  if (!p) return;
  if (e.target.closest('.camwrap, .vbox, input, select, textarea, a')) return;
  const x = e.clientX, y = e.clientY;
  lPress = { p, x, y, target: null, dragging: false,
    t: setTimeout(() => {
      if (lPress && lPress.p === p && !lPress.dragging) beginPanelDrag(p, x, y);
    }, 350) };
});
document.addEventListener('pointermove', e => {
  if (!lPress) return;
  if (!lPress.dragging) {
    if (Math.abs(e.clientX - lPress.x) + Math.abs(e.clientY - lPress.y) > 10) {
      clearTimeout(lPress.t); lPress = null;
    }
    return;
  }
  const p = lPress.p;
  const sc = lPress.sc || window.__screenScale || 1;
  lPress.dx = (e.clientX - lPress.sx) / sc;
  lPress.dy = (e.clientY - lPress.sy) / sc;
  p.style.transform = 'translate(' + lPress.dx + 'px,' + lPress.dy + 'px) scale(1.015)';
  const hit = document.elementsFromPoint(e.clientX, e.clientY)
    .map(el => el.closest && el.closest('.panel'))
    .find(q => q && q !== p);
  if (hit !== lPress.target) {
    if (lPress.target) lPress.target.classList.remove('drop-target');
    lPress.target = hit || null;
    if (hit) hit.classList.add('drop-target');
  }
}, { passive: true });
function endPanelDrag(commit) {
  if (!lPress) return;
  if (!lPress.dragging) { clearTimeout(lPress.t); lPress = null; return; }
  const p = lPress.p, t = lPress.target;
  p.classList.remove('dragging');
  p.style.transform = '';
  document.body.classList.remove('layout-drag');
  if (t) t.classList.remove('drop-target');
  lPress = null;
  if (commit && t) {
    swapPanels(p, t);
    saveLayoutOrder();
    shell();
    setTimeout(() => toast('布局已保存，刷新后保持'), 60);
  }
}
document.addEventListener('pointerup', () => endPanelDrag(true));
document.addEventListener('pointercancel', () => endPanelDrag(false));
window.addEventListener('blur', () => endPanelDrag(false));

/* ---------- 摄像头合成画面 ---------- */
const CAM_NAMES = {
  corridor: '东侧走廊', lobby: '一层大堂', garage: 'B1 车库',
  lift: '电梯轿厢', perimeter: '北门周界', plant: '设备机房'
};

function camPerson(s, cx, cy, sc, col) {
  const h = 52 * sc, w = 20 * sc;
  svgEl('ellipse', { cx, cy: cy - h * 0.78, rx: 6.2 * sc, ry: 7.4 * sc, fill: col }, s);
  svgEl('path', {
    d: 'M' + cx + ',' + (cy - h * 0.7) + ' C' + (cx - w * 0.5) + ',' + (cy - h * 0.34) +
      ' ' + (cx - w * 0.52) + ',' + (cy - h * 0.05) + ' ' + (cx - w * 0.48) + ',' + cy +
      ' L' + (cx - w * 0.2) + ',' + cy + ' L' + cx + ',' + (cy - h * 0.28) +
      ' L' + (cx + w * 0.2) + ',' + cy + ' L' + (cx + w * 0.48) + ',' + cy +
      ' C' + (cx + w * 0.52) + ',' + (cy - h * 0.05) + ' ' + (cx + w * 0.5) + ',' + (cy - h * 0.34) +
      ' ' + cx + ',' + (cy - h * 0.7), fill: col
  }, s);
}

function drawCam(wrap, kind, phase) {
  if (!wrap) return;
  const ph = phase === undefined ? 0.5 : phase;
  const s = svgEl('svg', { viewBox: '0 0 320 180', preserveAspectRatio: 'xMidYMid slice' }, null);
  svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: '#0f1621' }, s);

  if (kind === 'corridor') {
    svgEl('path', { d: 'M0,0 L112,56 L112,134 L0,180 Z', fill: '#18222f' }, s);
    svgEl('path', { d: 'M320,0 L208,56 L208,134 L320,180 Z', fill: '#18222f' }, s);
    svgEl('path', { d: 'M112,134 L208,134 L320,180 L0,180 Z', fill: '#232e3b' }, s);
    svgEl('path', { d: 'M112,56 L208,56 L320,0 L0,0 Z', fill: '#1a2432' }, s);
    svgEl('rect', { x: 148, y: 70, width: 40, height: 62, fill: '#2c3947', stroke: '#46596b' }, s);
    svgEl('rect', { x: 148, y: 70, width: 40, height: 62, fill: 'rgba(255,226,168,.10)' }, s);
    svgEl('ellipse', { cx: 168, cy: 150, rx: 78, ry: 22, fill: 'rgba(255,232,180,.09)' }, s);
    camPerson(s, 84 + ph * 46, 150, 0.86, '#0b1117');
    camPerson(s, 214 - ph * 34, 148, 0.98, '#0d141b');
  } else if (kind === 'lobby') {
    svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: '#141d29' }, s);
    svgEl('path', { d: 'M0,120 L320,120 L320,180 L0,180 Z', fill: '#202a37' }, s);
    svgEl('rect', { x: 96, y: 96, width: 128, height: 40, rx: 3, fill: '#2b3846', stroke: '#40525f' }, s);
    svgEl('rect', { x: 96, y: 96, width: 128, height: 8, fill: '#3c4c5b' }, s);
    svgEl('rect', { x: 24, y: 26, width: 62, height: 96, fill: 'rgba(150,210,255,.12)', stroke: '#3d566b' }, s);
    svgEl('rect', { x: 236, y: 26, width: 62, height: 96, fill: 'rgba(150,210,255,.12)', stroke: '#3d566b' }, s);
    svgEl('ellipse', { cx: 160, cy: 150, rx: 96, ry: 16, fill: 'rgba(180,220,255,.08)' }, s);
    camPerson(s, 118 + ph * 30, 148, 0.92, '#0c1218');
    camPerson(s, 206 - ph * 44, 146, 0.8, '#0e151c');
  } else if (kind === 'garage') {
    svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: '#0d141d' }, s);
    svgEl('path', { d: 'M0,74 L320,74 L320,180 L0,180 Z', fill: '#1a2029' }, s);
    for (let i = 0; i < 6; i++) {
      svgEl('line', { x1: 12 + i * 52, y1: 96, x2: -6 + i * 52, y2: 180, stroke: 'rgba(220,230,240,.30)', 'stroke-width': 2 }, s);
    }
    svgEl('rect', { x: 62, y: 104, width: 108, height: 44, rx: 6, fill: '#243040', stroke: '#3a4c5e' }, s);
    svgEl('rect', { x: 72, y: 92, width: 88, height: 22, rx: 6, fill: '#2b3a4b', stroke: '#43576a' }, s);
    svgEl('circle', { cx: 78, cy: 148, r: 7, fill: '#0b1017', stroke: '#2c3947' }, s);
    svgEl('circle', { cx: 154, cy: 148, r: 7, fill: '#0b1017', stroke: '#2c3947' }, s);
    svgEl('rect', { x: 226, y: 82, width: 12, height: 98, fill: '#1e2732' }, s);
    svgEl('ellipse', { cx: 232, cy: 174, rx: 26, ry: 6, fill: 'rgba(0,0,0,.4)' }, s);
    camPerson(s, 196 + ph * 26, 150, 0.82, '#0a0f15');
  } else if (kind === 'lift') {
    svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: '#161f2a' }, s);
    svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: 'none', stroke: '#24313d', 'stroke-width': 6 }, s);
    svgEl('rect', { x: 96, y: 0, width: 4, height: 180, fill: '#2a3644' }, s);
    svgEl('rect', { x: 220, y: 0, width: 4, height: 180, fill: '#2a3644' }, s);
    svgEl('rect', { x: 118, y: 18, width: 84, height: 26, rx: 3, fill: '#0b1420', stroke: '#2f4256' }, s);
    const fl = svgEl('text', { x: 160, y: 36, 'text-anchor': 'middle', fill: '#ff9a68', 'font-size': 14, 'font-family': 'Bahnschrift' }, s);
    fl.textContent = '6 ▲';
    svgEl('rect', { x: 30, y: 118, width: 260, height: 5, fill: '#2b3a48' }, s);
    svgEl('ellipse', { cx: 160, cy: 176, rx: 90, ry: 10, fill: 'rgba(0,0,0,.35)' }, s);
    camPerson(s, 108, 168, 1.0, '#0c1218');
    camPerson(s, 196, 168, 0.9, '#0e151c');
    camPerson(s, 150 + ph * 20, 168, 0.86, '#0b1117');
  } else if (kind === 'perimeter') {
    svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: '#0c1726' }, s);
    svgEl('rect', { x: 0, y: 96, width: 320, height: 84, fill: '#141d27' }, s);
    svgEl('rect', { x: 0, y: 96, width: 320, height: 10, fill: '#28323d' }, s);
    for (let i = 0; i < 16; i++) {
      svgEl('line', { x1: 10 + i * 20, y1: 96, x2: 10 + i * 20, y2: 80, stroke: '#33414f', 'stroke-width': 3 }, s);
    }
    svgEl('path', { d: 'M262,96 L262,60 L292,48 L292,96 Z', fill: '#141d27' }, s);
    camPerson(s, 150 + ph * 60, 172, 0.9, '#070b10');
    svgEl('ellipse', { cx: 150 + ph * 60, cy: 176, rx: 40, ry: 5, fill: 'rgba(0,0,0,.45)' }, s);
  } else {
    svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: '#121820' }, s);
    svgEl('rect', { x: 0, y: 128, width: 320, height: 52, fill: '#1b232d' }, s);
    svgEl('rect', { x: 18, y: 40, width: 64, height: 88, rx: 4, fill: '#212c39', stroke: '#38495a' }, s);
    svgEl('rect', { x: 18, y: 40, width: 64, height: 10, fill: '#2e3c4b' }, s);
    svgEl('rect', { x: 108, y: 54, width: 42, height: 74, rx: 18, fill: '#22303e', stroke: '#3c4f61' }, s);
    svgEl('rect', { x: 176, y: 96, width: 122, height: 10, rx: 4, fill: '#2a3a49' }, s);
    svgEl('rect', { x: 176, y: 118, width: 96, height: 10, rx: 4, fill: '#253442' }, s);
    svgEl('circle', { cx: 236, cy: 74, r: 12, fill: '#1c2836', stroke: '#3d5164' }, s);
    const t = svgEl('text', { x: 236, y: 78, 'text-anchor': 'middle', fill: '#66b8d8', 'font-size': 9 }, s);
    t.textContent = 'RUN';
    camPerson(s, 290 - ph * 30, 172, 0.78, '#0b1117');
  }

  for (let i = 0; i < 9; i++) {
    const x = Math.random() * 320, y = Math.random() * 180;
    svgEl('rect', { x, y, width: 2 + Math.random() * 24, height: 1, fill: 'rgba(190,225,255,.35)', class: 'cam-noise' }, s);
  }
  svgEl('rect', { x: 0, y: 0, width: 320, height: 180, fill: 'none', stroke: 'rgba(120,180,240,.10)', 'stroke-width': 2 }, s);

  wrap.innerHTML = '';
  wrap.appendChild(s);
  const scan = document.createElement('div');
  scan.className = 'cam-scan';
  wrap.appendChild(scan);
  const osd = document.createElement('div');
  osd.className = 'cam-osd';
  osd.innerHTML = '<span class="rec">●</span> ' + (CAM_NAMES[kind] || '监控画面');
  wrap.appendChild(osd);
  const ts = document.createElement('div');
  ts.className = 'cam-ts';
  const _n = new Date(), _p = n => String(n).padStart(2, '0');
  ts.textContent = _p(_n.getHours()) + ':' + _p(_n.getMinutes()) + ':' + _p(_n.getSeconds()) +
    '  F' + ('000' + Math.floor(Math.random() * 900)).slice(-4);
  wrap.appendChild(ts);
  const ds = document.createElement('div');
  ds.className = 'cam-desc';
  ds.textContent = '演示合成画面 · 非真实视频';
  wrap.appendChild(ds);
}

function initCams(root) {
  $$('.camwrap[data-cam]', root || document).forEach(w => drawCam(w, w.dataset.cam, Math.random()));
}

let _camTick = 0;
setInterval(() => {
  _camTick++;
  const now = new Date();
  const p = n => String(n).padStart(2, '0');
  const tstr = p(now.getHours()) + ':' + p(now.getMinutes()) + ':' + p(now.getSeconds());
  $$('.cam-ts').forEach((n, i) => {
    n.textContent = tstr + '  F' + ('000' + ((_camTick * 3 + i * 11) % 900)).slice(-4);
  });
  if (_camTick % 8 === 0) {
    $$('.camwrap[data-cam]').forEach(w => drawCam(w, w.dataset.cam, Math.random()));
  }
}, 1000);
"""
