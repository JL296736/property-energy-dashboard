# -*- coding: utf-8 -*-
"""视图：总控首页 / 告警中心 / 能源三屏"""

TPL_INDEX = r"""
<div class="col-left">
  <div class="panel" style="flex:1.05">
    <div class="p-head"><div class="p-title">能耗与节能趋势</div>
      <div class="p-extra"><span class="tag on rng-e" onclick="switchEnergyRange(this,'day')">今日</span>
      <span class="tag" onclick="switchEnergyRange(this,'month')">本月</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chEnergy"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00d4ff"></i>实际能耗</span>
      <span><i style="background:#7c4dff"></i>基准能耗</span><span style="color:#00e676">柱线差值 = 节电量</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">分项能耗占比</div>
      <div class="p-extra"><span class="pill">本月 428,600 kWh</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnShare"></div><div id="lgShare"></div></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分项节能排行</div>
      <div class="p-extra"><span class="tag">TOP6 · kWh</span></div></div>
    <div class="p-body" id="rankSave"></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.62">
    <div class="p-head"><div class="p-title">全局空间监控 · 九模块状态</div>
      <div class="p-extra">
        <span class="tag on" onclick="switchView(this,'space')">空间视图</span>
        <span class="tag" onclick="switchView(this,'topo')">拓扑视图</span>
        <span class="pill warn" id="mapStats">在线 612 · 离线 22 · 报警 3</span></div></div>
    <div class="p-body" style="padding-top:.3vh">
      <div class="plan-wrap" id="planBox"></div>
      <div class="legend-chips" style="justify-content:center;margin-top:.2vh">
        <span><i style="background:#00e676"></i>正常</span><span><i style="background:#00d4ff"></i>运行中</span>
        <span><i style="background:#ffa940"></i>待处理</span><span><i style="background:#ff4d5e"></i>告警</span>
        <span><i style="background:#8b9bb8"></i>离线</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">实时告警信息流</div>
      <div class="p-extra"><span class="tag red">紧急 1</span><span class="tag">待处理 3</span>
      <span class="tag" onclick="go('alarm')">全部告警 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="alarmMini"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">告警分类</div>
      <div class="p-extra"><span class="pill bad">今日 9 条</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnAlarm"></div><div id="lgAlarm"></div></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">告警趋势</div>
      <div class="p-extra"><span class="tag on rng-a" onclick="switchAlarmRange(this,7)">近 7 天</span>
      <span class="tag" onclick="switchAlarmRange(this,30)">30 天</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chAlarmTrend"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">设备健康</div>
      <div class="p-extra"><span class="pill ok">综合 96.4%</span></div></div>
    <div class="p-body" id="healthList"></div>
  </div>
</div>
"""

TPL_ALARM = r"""
<div class="col-left" style="width:19%">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">筛选</div></div>
    <div class="p-body" style="gap:.5vh">
      <div style="font-size:.5vw;color:#7d93bd">级别</div>
      <div style="display:flex;flex-wrap:wrap;gap:.3vw" id="fLv">
        <span class="tag on">全部</span><span class="tag">紧急</span><span class="tag">重要</span><span class="tag">一般</span></div>
      <div style="font-size:.5vw;color:#7d93bd;margin-top:.6vh">模块</div>
      <div style="display:flex;flex-wrap:wrap;gap:.3vw" id="fMod">
        <span class="tag on">全部</span><span class="tag">消防</span><span class="tag">电梯</span>
        <span class="tag">充电</span><span class="tag">门禁</span><span class="tag">能耗</span><span class="tag">污水</span></div>
      <div style="font-size:.5vw;color:#7d93bd;margin-top:.6vh">状态</div>
      <div style="display:flex;flex-wrap:wrap;gap:.3vw" id="fSt">
        <span class="tag on">全部</span><span class="tag">待确认</span><span class="tag">处理中</span><span class="tag">已关闭</span></div>
      <div style="margin-top:auto;display:flex;flex-direction:column;gap:.4vh">
        <div class="kv"><span class="k">今日总数</span><span class="v">9 条</span></div>
        <div class="kv"><span class="k">平均确认</span><span class="v">2 分 12 秒</span></div>
        <div class="kv"><span class="k">闭环率</span><span class="v">66.7%</span></div>
      </div>
    </div>
  </div>
</div>
<div class="col-center">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">告警中心 · 闭环处置</div>
      <div class="p-extra"><span class="pill">共 12 条记录</span><span class="tag" onclick="toast('已导出 CSV（演示）')">导出</span>
      <span class="tag red">一键升级超时</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="alarmFull"></div></div>
  </div>
</div>
<div class="col-right" style="width:26%">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">处置时效</div></div>
    <div class="p-body"><div class="chart-wrap" id="chSla"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">告警来源分布</div></div>
    <div class="p-body"><div class="share-body"><div class="share-donut" id="dnSrc"></div><div id="lgSrc"></div></div></div>
  </div>
</div>
"""

TPL_ENERGY = r"""
<div class="col-left">
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">分项能耗占比</div>
      <div class="p-extra"><span class="pill">428,600 kWh</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnShare2"></div><div id="lgShare2"></div></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">峰谷平电量</div>
      <div class="p-extra"><span class="tag">本月</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chTou"></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">分项表计</div>
      <div class="p-extra"><span class="tag" onclick="go('plat-device')">台账 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="meterTbl"></div></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.3">
    <div class="p-head"><div class="p-title">24 小时能耗曲线 · 实际 vs 基准</div>
      <div class="p-extra"><span class="pill ok">节电 15.1%</span>
      <span class="tag on rng-e2" onclick="switchEnergyRange2(this,'day')">今日</span>
      <span class="tag" onclick="switchEnergyRange2(this,'month')">30 天</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chEnergy2"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分项用电明细</div>
      <div class="p-extra"><span class="tag">今日 · 15 分钟粒度</span></div></div>
    <div class="p-body"><div class="tbl" id="subTbl"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">最大需量监测</div>
      <div class="p-extra"><span class="pill warn">512 / 520 kW</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chDemand"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">近期异常</div>
      <div class="p-extra"><span class="tag" onclick="go('energy-demand')">全部 →</span></div></div>
    <div class="p-body" style="gap:.4vh" id="energyAbn"></div>
  </div>
</div>
"""


def _init_index():
    return r"""
function switchView(el, v) {
  $$('.tag', el.parentNode).forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  drawPlan('planBox');
}
function switchEnergyRange(el, r) {
  state.energyRange = r;
  $$('.tag', el.parentNode).forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  const d = r === 'day' ? ENERGY_CURVE : { time: ENERGY_DAYS.time, actual: ENERGY_DAYS.actual, expect: ENERGY_DAYS.expect };
  drawLine('chEnergy', { labels: d.time, series: [
    { data: d.expect, color: '#7c4dff', dash: true, width: 1.3 },
    { data: d.actual, color: '#00d4ff', bar: true }
  ]});
}
function switchAlarmRange(el, n) {
  state.alarmRange = n;
  $$('.tag', el.parentNode).forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  const lab = n === 7 ? ['周一','周二','周三','周四','周五','周六','周日'] :
    Array.from({length:15},(_, i)=>String(i*2+1));
  const total = n === 7 ? [6,9,5,11,8,4,9] : [7,6,8,9,5,7,11,8,6,9,4,7,9,6,5];
  const done = n === 7 ? [6,7,5,9,7,4,8] : [7,5,7,8,5,6,9,7,6,8,4,6,8,6,5];
  drawLine('chAlarmTrend', { labels: lab, max: 12, series: [
    { data: total, color: '#ff4d5e', fill: true },
    { data: done, color: '#00e676' }
  ]});
}
function initIndex() {
  const e0 = $('.rng-e');
  if (e0) switchEnergyRange(e0, state.energyRange || 'day');
  drawDonut('dnShare', SUB_SHARE, { center: '4.29', unit: '万 kWh' });
  document.getElementById('lgShare').innerHTML = legendHtml(SUB_SHARE);
  document.getElementById('rankSave').innerHTML = rankHtml(SAVE_RANK, '');
  drawDonut('dnAlarm', ALARM_CAT.map(a => [a[0], a[1], a[2]]), { center: '9', unit: '条今日' });
  document.getElementById('lgAlarm').innerHTML = legendHtml(ALARM_CAT.map(a => [a[0], a[1], a[2]]));
  const a0 = $('.rng-a');
  if (a0) switchAlarmRange(a0, state.alarmRange || 7);
  document.getElementById('healthList').innerHTML = onlineHtml([
    ['消防', 99.6, '#00e676'], ['门禁', 98.4, '#00e676'], ['监控', 97.9, '#00d4ff'],
    ['电梯', 96.2, '#00d4ff'], ['空调', 95.8, '#00d4ff'], ['污水', 95.1, '#ffa940'],
    ['能源', 94.6, '#ffa940'], ['车库', 97.2, '#00d4ff'], ['充电', 94.0, '#ffa940']
  ]);
  drawPlan('planBox');
  renderAlarmMini();
}
function renderAlarmMini() {
  const rows = ALARMS.slice(0, 6);
  document.getElementById('alarmMini').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">级别</span>' +
    '<span class="cell" style="width:24%">位置</span><span class="cell" style="flex:1">告警内容</span>' +
    '<span class="cell" style="width:14%">时间</span><span class="cell" style="width:12%">状态</span></div>' +
    '<div class="tbl-body">' + rows.map(r =>
      '<div class="tbl-row' + (r[1] === '紧急' ? ' blink' : '') + '">' +
      '<span class="cell" style="width:12%">' + lvTag(r[1]) + '</span>' +
      '<span class="cell" style="width:24%;color:#cfe3ff">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[4] + '</span>' +
      '<span class="cell" style="width:14%;color:#7d93bd">' + r[5].slice(0, 5) + '</span>' +
      '<span class="cell" style="width:12%">' + stTag(r[6]) + '</span></div>').join('') + '</div>';
}

/* ---------- 园区平面 ---------- */
function drawPlan(id) {
  const b = box(id); if (!b) return;
  const W = b.W, H = b.H;
  const svg = svgEl('svg', { viewBox: '0 0 900 460', preserveAspectRatio: 'xMidYMid meet' }, null);
  const s = svg;
  // 底图
  svgEl('rect', { x: 6, y: 6, width: 888, height: 448, rx: 10, fill: 'rgba(6,20,48,.55)', stroke: 'rgba(0,174,255,.3)', 'stroke-width': 1 }, s);
  // 道路
  svgEl('rect', { x: 6, y: 216, width: 888, height: 28, fill: 'rgba(0,120,255,.08)' }, s);
  const road1 = svgEl('text', { x: 460, y: 236, 'text-anchor': 'middle', fill: 'rgba(120,170,230,.5)', 'font-size': 11, 'letter-spacing': 6 }, s);
  road1.textContent = '园 区 主 干 道';
  // 九模块热区
  const zones = [
    ['能源', 'energy', 40, 30, 240, 155, '#00d4ff', '142 台 · 正常'],
    ['车库', 'parking', 300, 30, 240, 155, '#00d4ff', '38 台 · 余位 46'],
    ['电梯', 'lift', 560, 30, 240, 155, '#ff4d5e', '12 台 · 1 台困人'],
    ['污水', 'water', 40, 260, 240, 160, '#ffa940', '46 台 · H₂S 超限'],
    ['空调', 'ac', 300, 260, 240, 160, '#00d4ff', '86 台 · 2 台待机'],
    ['门禁', 'door', 560, 260, 240, 160, '#00e676', '118 台 · 全部在线'],
  ];
  // 消防 / 监控 / 充电 / 平台 放在右侧竖排
  const small = [
    ['消防', 'fire', 830, 30, 64, 62, '#ff4d5e', '64 点'],
    ['监控', 'cctv', 830, 100, 64, 62, '#ffa940', '96 路'],
    ['充电', 'charger', 830, 260, 64, 60, '#ff4d5e', '10 台'],
    ['平台', 'plat-device', 830, 328, 64, 60, '#00d4ff', '612 台'],
  ];
  zones.filter(z => z[4] > 0).forEach(z => {
    const [name, key, x, y, w, h, color, sub] = z;
    const g = svgEl('g', { style: 'cursor:pointer' }, s);
    g.setAttribute('onclick', 'go(\'' + key + '\')');
    svgEl('rect', { x, y, width: w, height: h, rx: 8, fill: 'rgba(10,32,70,.66)', stroke: color, 'stroke-width': 1.2, opacity: .95 }, g);
    if (color === '#ff4d5e') {
      svgEl('rect', { x, y, width: w, height: h, rx: 8, fill: 'none', stroke: color, 'stroke-width': 2, opacity: .5 }, g)
        .setAttribute('class', 'pulse');
    }
    const t = svgEl('text', { x: x + 14, y: y + 26, fill: '#eaf6ff', 'font-size': 17, 'font-weight': 600 }, g);
    t.textContent = name;
    const u = svgEl('text', { x: x + 14, y: y + 46, fill: '#8fa8cf', 'font-size': 11 }, g);
    u.textContent = sub;
    // 状态灯
    svgEl('circle', { cx: x + w - 18, cy: y + 20, r: 4, fill: color }, g);
    svgEl('circle', { cx: x + w - 18, cy: y + 20, r: 8, fill: color, opacity: .25 }, g);
    // 设备点位
    for (let i = 0; i < 6; i++) {
      svgEl('circle', { cx: x + 20 + (i % 3) * 22, cy: y + h - 26 + Math.floor(i / 3) * 16, r: 2,
        fill: i < 5 ? 'rgba(0,212,255,.75)' : color }, g);
    }
  });
  // 小节点
  small.forEach(([name, key, x, y, w, h, color, sub]) => {
    const g = svgEl('g', { style: 'cursor:pointer' }, s);
    g.setAttribute('onclick', 'go(\'' + key + '\')');
    svgEl('rect', { x, y, width: w, height: h, rx: 6, fill: 'rgba(10,32,70,.6)', stroke: color, 'stroke-width': 1 }, g);
    const t = svgEl('text', { x: x + 9, y: y + 20, fill: '#dcebff', 'font-size': 12, 'font-weight': 600 }, g);
    t.textContent = name;
    const u = svgEl('text', { x: x + 9, y: y + 38, fill: '#7d93bd', 'font-size': 9 }, g);
    u.textContent = sub;
    svgEl('circle', { cx: x + w - 10, cy: y + 13, r: 3, fill: color }, g);
  });
  // 出入口与流向
  const flow = svgEl('path', {
    d: 'M120,232 Q300,222 460,232 T840,230', stroke: '#00d4ff', 'stroke-width': 1.4,
    fill: 'none', 'stroke-dasharray': '8 6', opacity: .65
  }, s);
  b.el.innerHTML = '';
  b.el.appendChild(s);
}
"""


def _init_alarm():
    return r"""
function initAlarm() {
  if (!state.alarmRange) state.alarmRange = 7;
  drawSla();
  drawDonut('dnSrc', [['消防', 5, '#ff4d5e'], ['电梯', 2, '#ffa940'], ['能耗', 2, '#00d4ff'],
    ['充电', 1, '#ff8a65'], ['门禁', 1, '#ffd54f'], ['污水', 1, '#00e676']], { center: '12', unit: '条' });
  document.getElementById('lgSrc').innerHTML = legendHtml([['消防', 5, '#ff4d5e'], ['电梯', 2, '#ffa940'],
    ['能耗', 2, '#00d4ff'], ['充电', 1, '#ff8a65'], ['门禁', 1, '#ffd54f'], ['污水', 1, '#00e676']]);
  renderAlarmFull();
  // 筛选交互
  ['fLv', 'fMod', 'fSt'].forEach(id => {
    document.getElementById(id).addEventListener('click', e => {
      const t = e.target.closest('.tag'); if (!t) return;
      $$('#' + id + ' .tag').forEach(x => x.classList.remove('on'));
      t.classList.add('on');
      renderAlarmFull();
    });
  });
}
function drawSla() {
  drawLine('chSla', { labels: ['0-1','1-3','3-10','10-30','>30'], max: 8, series: [
    { data: [6, 9, 4, 2, 1], color: '#ffa940', bar: true }
  ]});
}
function renderAlarmFull() {
  const lv = ($$('#fLv .tag.on')[0] || {}).textContent || '全部';
  const mod = ($$('#fMod .tag.on')[0] || {}).textContent || '全部';
  const st = ($$('#fSt .tag.on')[0] || {}).textContent || '全部';
  const rows = ALARMS.filter(r => (lv === '全部' || r[1] === lv) && (mod === '全部' || r[2] === mod) && (st === '全部' || r[6] === st));
  const t = document.getElementById('alarmFull');
  if (!t) return;
  t.innerHTML = '<div class="tbl-hd">' +
    '<span class="cell" style="width:10%">级别</span><span class="cell" style="width:8%">模块</span>' +
    '<span class="cell" style="width:18%">位置</span><span class="cell" style="flex:1">告警内容</span>' +
    '<span class="cell" style="width:9%">时间</span><span class="cell" style="width:11%">状态</span>' +
    '<span class="cell" style="width:12%">操作</span></div>' +
    '<div class="tbl-body">' + rows.map(r =>
      '<div class="tbl-row' + (r[1] === '紧急' ? ' blink' : '') + '">' +
      '<span class="cell" style="width:10%">' + lvTag(r[1]) + '</span>' +
      '<span class="cell" style="width:8%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[4] + '</span>' +
      '<span class="cell" style="width:9%;color:#7d93bd">' + r[5] + '</span>' +
      '<span class="cell" style="width:11%">' + stTag(r[6]) + '</span>' +
      '<span class="cell" style="width:12%">' +
        '<span class="act" onclick="toast(\'已确认：' + r[0] + '\')">确认</span>　' +
        '<span class="act" onclick="toast(\'已转工单 WO-2411 指派维保\')">转工单</span></span></div>').join('') +
    (rows.length ? '' : '<div style="padding:2vh 0;text-align:center;color:#5a6b8c;font-size:.52vw">该条件下无记录</div>') +
    '</div>';
}
"""


def _init_energy():
    return r"""
function switchEnergyRange2(el, r) {
  state.energyRange = r;
  $$('.tag', el.parentNode).forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  const d = r === 'day' ? ENERGY_CURVE : { time: ENERGY_DAYS.time, actual: ENERGY_DAYS.actual, expect: ENERGY_DAYS.expect };
  drawLine('chEnergy2', { labels: d.time, series: [
    { data: d.expect, color: '#7c4dff', dash: true, width: 1.4, fill: true },
    { data: d.actual, color: '#00d4ff', width: 2, endLabel: '当前' }
  ]});
}
function initEnergy() {
  drawDonut('dnShare2', SUB_SHARE, { center: '428.6', unit: 'MWh' });
  document.getElementById('lgShare2').innerHTML = legendHtml(SUB_SHARE);
  drawLine('chTou', { labels: ['峰','平','谷'], max: 220, series: [
    { data: [168.4, 186.2, 74.0], color: '#0091ea', bar: true }
  ]});
  const e2 = $('.rng-e2');
  if (e2) switchEnergyRange2(e2, state.energyRange || 'day');
  drawLine('chDemand', { labels: ['0','4','8','12','16','20','24'], max: 560, threshold: { value: 520, label: '阈值 520kW' },
    series: [{ data: [318, 296, 402, 486, 512, 448, 362], color: '#ffa940', width: 2, fill: true }] });

  const m = document.getElementById('meterTbl');
  m.innerHTML = '<div class="tbl-hd"><span class="cell" style="width:30%">表计</span>' +
    '<span class="cell" style="flex:1">读数</span><span class="cell" style="width:22%">状态</span></div>' +
    '<div class="tbl-body">' + METERS.map(x =>
      '<div class="tbl-row"><span class="cell" style="width:30%;color:#cfe3ff">' + x[1] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift,sans-serif">' + x[3] + ' <span style="color:#5a6b8c">' + x[4] + '</span></span>' +
      '<span class="cell" style="width:22%"><span class="st-dot" style="background:#00e676"></span>在线</span></div>').join('') + '</div>';

  document.getElementById('subTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">分项</span>' +
    '<span class="cell" style="flex:1">今日用电</span><span class="cell" style="width:18%">占比</span>' +
    '<span class="cell" style="width:22%">同比</span></div>' +
    '<div class="tbl-body">' + [['空调', '1,284', '34.2%', '+3.2%'], ['照明', '1,074', '28.6%', '-8.4%'],
      ['动力', '691', '18.4%', '-2.1%'], ['特殊用电', '360', '9.6%', '+0.6%'],
      ['充电桩', '233', '6.2%', '+12.4%'], ['其他', '113', '3.0%', '-1.2%']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:22%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift,sans-serif">' + r[1] + ' kWh</span>' +
      '<span class="cell" style="width:18%;color:#8fa8cf">' + r[2] + '</span>' +
      '<span class="cell" style="width:22%;color:' + (r[3].startsWith('-') ? '#00e676' : '#ffa940') + '">' + r[3] + '</span></div>').join('') + '</div>';

  document.getElementById('energyAbn').innerHTML = [
    ['夜间基载偏高', '3F 分表 · 22:00-06:00 均值 12.4kWh，超基线 22%', 'warn'],
    ['三相不平衡', '动力分项 B 相偏差 8.6%', 'warn'],
    ['表计通讯中断', 'WM-3F 水表 · 已离线 42 分钟', 'bad'],
    ['需量接近阈值', '512kW / 520kW · 剩余 8kW', 'warn']
  ].map(x => '<div class="pill ' + x[2] + '" style="display:flex;justify-content:space-between">' +
    '<span>' + x[0] + '</span><span style="color:#9db4dd">' + x[1] + '</span></div>').join('');
}
"""

VIEW_INDEX = {
    'key': 'index', 'module': None, 'title': '总控中心', 'group': '总控中心',
    'kpis': ['power', 'save', 'rate', 'carbon', 'alarm', 'todo', 'chain', 'online'],
    'body': TPL_INDEX, 'init': 'initIndex',
}

VIEW_ALARM = {
    'key': 'alarm', 'module': 'plat', 'title': '告警中心', 'group': '平台',
    'kpis': [
        {'t': '今日告警', 'v': '9', 'u': '条', 'd': '紧急 1 · 重要 3 · 一般 5', 'ac': '#ff4d5e'},
        {'t': '待确认', 'v': '3', 'u': '条', 'd': '超时 0', 'ac': '#ffa940'},
        {'t': '平均确认时长', 'v': '2', 'u': '分 12 秒', 'd': '目标 ≤ 3 分钟', 'ac': '#00d4ff'},
        {'t': '闭环率', 'v': '66.7', 'u': '%', 'd': '较昨日 ↑ 8.2%', 'ac': '#00e676'},
        {'t': '误报率', 'v': '4.2', 'u': '%', 'd': '近 30 天', 'ac': '#00d4ff'},
    ],
    'body': TPL_ALARM, 'init': 'initAlarm',
}

VIEW_ENERGY = {
    'key': 'energy', 'module': 'energy', 'title': '能源总控', 'group': '能源',
    'kpis': ['power', 'save', 'rate', 'carbon', {'t': '最大需量', 'v': '512', 'u': 'kW', 'd': '阈值 520 · 剩余 8kW', 'ac': '#ffa940'}],
    'body': TPL_ENERGY, 'init': 'initEnergy',
}
