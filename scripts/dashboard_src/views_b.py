# -*- coding: utf-8 -*-
"""视图：消防两屏 + 电梯两屏"""

TPL_FIRE = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">火灾报警主机</div>
      <div class="p-extra"><span class="pill ok">自动</span></div></div>
    <div class="p-body" style="gap:.5vh">
      <div class="kv"><span class="k">主机型号</span><span class="v">海湾 GST5000</span></div>
      <div class="kv"><span class="k">回路</span><span class="v">4 路 · 全部在线</span></div>
      <div class="kv"><span class="k">接入点位</span><span class="v">82 / 82</span></div>
      <div class="kv"><span class="k">通讯</span><span class="v" style="color:#8cffc1">正常 · 心跳 12s</span></div>
      <div style="margin-top:auto;display:flex;flex-direction:column;gap:.3vh">
        <div class="pill ok" style="justify-content:space-between"><span>主电源</span><span>220V 正常</span></div>
        <div class="pill ok" style="justify-content:space-between"><span>备电</span><span>24V · 98%</span></div>
        <div class="pill warn" style="justify-content:space-between"><span>3F 东侧烟感</span><span>报警</span></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:1.05">
    <div class="p-head"><div class="p-title">探测器类型分布</div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnFireType"></div><div id="lgFireType"></div></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">楼层点位统计</div>
      <div class="p-extra"><span class="tag" onclick="go('fire-water')">水系统 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="fireFloorTbl"></div></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.7">
    <div class="p-head"><div class="p-title">楼层点位图 · 图形化定位</div>
      <div class="p-extra" id="fireFloorTabs">
        <span class="tag on" onclick="switchFloor(this,'3F')">3F</span>
        <span class="tag" onclick="switchFloor(this,'1F')">1F</span>
        <span class="tag" onclick="switchFloor(this,'B1')">B1</span>
        <span class="tag" onclick="switchFloor(this,'5F')">5F</span>
        <span class="pill bad">3F 东侧烟感报警</span></div></div>
    <div class="p-body" style="padding-top:.3vh">
      <div class="plan-wrap" id="fireFloorBox"></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">实时报警</div>
      <div class="p-extra"><span class="pill bad">1 条待确认</span><span class="tag" onclick="go('alarm')">告警中心 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="fireAlarmTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel alert" style="flex:1.05">
    <div class="p-head"><div class="p-title">联动预案 · 消防应急</div>
      <div class="p-extra"><span class="tag red" onclick="go('fire-link')">进入联动大屏 →</span></div></div>
    <div class="p-body" style="gap:.35vh" id="fireChainMini"></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">值班与处置</div>
      <div class="p-extra"><span class="pill">值班 2 人</span></div></div>
    <div class="p-body" style="gap:.45vh">
      <div class="kv"><span class="k">当班</span><span class="v">黄*明 · 08:00-20:00</span></div>
      <div class="kv"><span class="k">火警确认</span><span class="v" style="color:#ff8a93">等待现场确认</span></div>
      <div class="kv"><span class="k">已用时</span><span class="v" id="fireElapse">01:12</span></div>
      <div class="kv"><span class="k">119 对接</span><span class="v">一键拨号 · 未触发</span></div>
      <div style="margin-top:auto;display:flex;gap:.4vw">
        <span class="mbtn go" style="flex:1;text-align:center" onclick="startFireChain()">触发联动</span>
        <span class="mbtn no" style="flex:1;text-align:center" onclick="toast('已标记为误报，转入复盘')">标记误报</span>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">合规上报</div>
      <div class="p-extra"><span class="pill ok">已接入</span></div></div>
    <div class="p-body">
      <div class="kv"><span class="k">城市消防平台</span><span class="v">GB/T 26875 · 在线</span></div>
      <div class="kv"><span class="k">今日上报</span><span class="v">12 条 · 成功 12</span></div>
      <div class="kv"><span class="k">巡检计划</span><span class="v">本月完成 18/20</span></div>
    </div>
  </div>
</div>
"""

TPL_FIRE_LINK = r"""
<div style="flex:1;display:flex;flex-direction:column;gap:.7vh;min-height:0">
  <div class="panel alert" style="flex:none">
    <div class="p-body" style="flex-direction:row;align-items:center;gap:.8vw;padding:.6vh .8vw">
      <span class="lv lv-1" style="font-size:.58vw;padding:.28vh .5vw">紧急火警</span>
      <span style="font-size:.78vw;color:#fff;font-weight:600;letter-spacing:.6px">3F 东侧烟感 · 烟雾浓度 0.42%obs/m</span>
      <span class="pill bad" id="chainClock">T+00:00</span>
      <span class="pill">预案：消防应急联动 V2.1</span>
      <span style="margin-left:auto;display:flex;gap:.4vw">
        <span class="mbtn go" onclick="startFireChain()">▶ 重放演练</span>
        <span class="mbtn no" onclick="demoReset()">复位</span>
        <span class="mbtn no" onclick="toast('演练报告已生成（演示）')">导出报告</span>
      </span>
    </div>
  </div>

  <div class="panel" style="flex:none">
    <div class="p-head"><div class="p-title">联动执行链条 · 8 步</div>
      <div class="p-extra"><span class="pill" id="chainStat">0 / 8 已完成</span></div></div>
    <div class="p-body" style="padding-bottom:.5vh" id="chainBox"></div>
  </div>

  <div style="display:flex;gap:.52vw;flex:1;min-height:0">
    <div class="panel" style="flex:1.25">
      <div class="p-head"><div class="p-title">执行日志</div>
        <div class="p-extra"><span class="pill">逐步留痕 · 可导出</span></div></div>
      <div class="p-body" style="padding-bottom:.4vh"><div class="logbox" id="chainLog"></div></div>
    </div>
    <div class="panel" style="flex:1">
      <div class="p-head"><div class="p-title">现场视频 · 四宫格</div>
        <div class="p-extra"><span class="pill bad">3F 东侧</span></div></div>
      <div class="p-body" style="padding-bottom:.5vh">
        <div class="vgrid" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">
          <div class="vbox alarm"><div class="camwrap" data-cam="corridor"></div>
            <div class="ln"><span>CAM-3F-07 · 东侧走廊</span><span class="on">● REC</span></div></div>
          <div class="vbox"><div class="camwrap" data-cam="corridor"></div>
            <div class="ln"><span>CAM-3F-08 · 烟感位</span><span class="on">● REC</span></div></div>
          <div class="vbox"><div class="camwrap" data-cam="lobby"></div>
            <div class="ln"><span>CAM-1F-02 · 大堂</span><span class="on">● REC</span></div></div>
          <div class="vbox"><div class="camwrap" data-cam="garage"></div>
            <div class="ln"><span>CAM-B1-01 · 车库入口</span><span class="on">● REC</span></div></div>
        </div>
      </div>
    </div>
    <div class="panel" style="flex:.9">
      <div class="p-head"><div class="p-title">联动结果</div></div>
      <div class="p-body" style="gap:.4vh">
        <div class="kv"><span class="k">门禁释放</span><span class="v" style="color:#8cffc1">12 / 12 扇</span></div>
        <div class="kv"><span class="k">电梯迫降</span><span class="v" style="color:#8cffc1">6 / 6 台</span></div>
        <div class="kv"><span class="k">道闸抬杆</span><span class="v" style="color:#8cffc1">4 / 4 台</span></div>
        <div class="kv"><span class="k">充电断电</span><span class="v" style="color:#8cffc1">10 / 10 台</span></div>
        <div class="kv"><span class="k">广播疏散</span><span class="v" style="color:#8cffc1">全区域</span></div>
        <div class="kv"><span class="k">总耗时</span><span class="v" id="chainTotal">—</span></div>
        <div style="margin-top:auto">
          <div class="pill bad" style="display:block;text-align:center;padding:.6vh">全过程仅记录，不下发真实控制</div>
        </div>
      </div>
    </div>
  </div>

  <div class="panel" style="flex:none">
    <div class="p-body" style="padding:.5vh .8vw">
      <div style="display:flex;align-items:center;gap:.5vw;font-size:.5vw;color:#7d93bd">
        <span style="flex:none">时间轴</span>
        <div style="flex:1;height:.5vh;border-radius:3px;background:rgba(148,180,255,.12);position:relative;overflow:hidden">
          <div id="tlBar" style="height:100%;width:0;background:linear-gradient(90deg,#00d4ff,#00e676);transition:width .4s"></div>
        </div>
        <span id="tlTxt" style="flex:none;font-family:Bahnschrift;color:#eaf6ff">T+0.0s</span>
      </div>
    </div>
  </div>
</div>
"""

TPL_LIFT = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">六台电梯状态</div>
      <div class="p-extra"><span class="pill">12 台 · 6 组</span></div></div>
    <div class="p-body" id="liftList" style="gap:.4vh;display:grid;grid-template-rows:repeat(6,1fr)"></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.55">
    <div class="p-head"><div class="p-title">单梯运行剖面</div>
      <div class="p-extra" id="liftTabs">
        <span class="tag on" onclick="switchLift(this,'L1')">1# 客梯</span>
        <span class="tag" onclick="switchLift(this,'L2')">2# 客梯</span>
        <span class="tag" onclick="switchLift(this,'L3')">3# 客梯</span>
        <span class="tag" onclick="switchLift(this,'L5')">1# 货梯</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="lift-wrap" id="liftBox"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日运行数据</div>
      <div class="p-extra"><span class="tag" onclick="go('lift-maint')">维保台账 →</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chLiftRun"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">单梯能耗</div>
      <div class="p-extra"><span class="pill ok">↓ 12.4% 同比</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chLiftKwh"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">运行指标</div></div>
    <div class="p-body" id="liftMetrics"></div>
  </div>
</div>
"""

TPL_LIFT_ALARM = r"""
<div class="col-left">
  <div class="panel alert" style="flex:none">
    <div class="p-head"><div class="p-title">困人事件</div>
      <div class="p-extra"><span class="pill bad">进行中</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">电梯</span><span class="v">2# 客梯 · L2</span></div>
      <div class="kv"><span class="k">位置</span><span class="v">6F / 10F · 平层区</span></div>
      <div class="kv"><span class="k">被困人数</span><span class="v">3 人</span></div>
      <div class="kv"><span class="k">触发</span><span class="v">轿厢一键呼救 08:36:40</span></div>
      <div class="kv"><span class="k">已用时</span><span class="v" style="color:#ff8a93" id="rescueTimer">02:14</span></div>
      <div id="rescue" style="margin-top:.4vh"></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">处置流程</div></div>
    <div class="p-body" style="gap:.35vh" id="rescueSteps"></div>
  </div>
</div>
<div class="col-center">
  <div class="panel hero" style="flex:1.3">
    <div class="p-head"><div class="p-title">轿厢视频与对讲</div>
      <div class="p-extra"><span class="pill bad">● 通话中 00:46</span></div></div>
    <div class="p-body" style="padding-bottom:.5vh">
      <div class="vgrid" style="grid-template-columns:1.4fr 1fr">
        <div class="vbox"><div class="camwrap" data-cam="lift"></div>
          <div class="ln"><span>CAM-L2-CAB · 轿厢</span><span class="on">● REC</span></div></div>
        <div style="display:flex;flex-direction:column;gap:.4vh">
          <div class="pill ok" style="justify-content:space-between"><span>对讲通道</span><span>五方对讲 · 已接通</span></div>
          <div class="pill" style="justify-content:space-between"><span>通话对象</span><span>值班岗 黄*明</span></div>
          <div class="pill warn" style="justify-content:space-between"><span>安抚录音</span><span>循环播放中</span></div>
          <div class="pill" style="justify-content:space-between"><span>维保派单</span><span>粤电梯维保 · 12 分钟到达</span></div>
          <div style="margin-top:auto;display:flex;gap:.4vw">
            <span class="mbtn go" style="flex:1;text-align:center" onclick="toast('已拨打 119/维保单位（演示）')">通知 119</span>
            <span class="mbtn no" style="flex:1;text-align:center" onclick="toast('救援完成，事件已闭环')">完成救援</span>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">同类历史事件</div>
      <div class="p-extra"><span class="pill">近 90 天 3 起</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="rescueHist"></div></div>
  </div>
</div>
<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">救援时效统计</div></div>
    <div class="p-body"><div class="chart-wrap" id="chRescue"></div>
      <div style="display:flex;justify-content:space-between;font-size:.5vw;color:#7d93bd;margin-top:.3vh">
        <span>平均 8.4 分钟</span><span>目标 ≤ 15 分钟</span></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">安全策略</div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill ok" style="justify-content:space-between"><span>困人自动报警</span><span>已启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>轿厢视频联动</span><span>已启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>超时升级</span><span>5 分钟未处置 → 上级</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>电动车阻梯</span><span>需厂商书面同意</span></div>
    </div>
  </div>
</div>
"""


def _init_fire():
    return r"""
function switchFloor(el, f) {
  $$('#fireFloorTabs .tag').forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  state.fireFloor = f;
  drawFireFloor('fireFloorBox', f);
}
function initFire() {
  drawDonut('dnFireType', [['烟感', 52, '#ff4d5e'], ['温感', 14, '#ffa940'],
    ['手报', 10, '#00d4ff'], ['声光', 6, '#7c4dff']], { center: '82', unit: '点位' });
  document.getElementById('lgFireType').innerHTML = legendHtml([['烟感', 52, '#ff4d5e'],
    ['温感', 14, '#ffa940'], ['手报', 10, '#00d4ff'], ['声光', 6, '#7c4dff']]);
  const ft = document.getElementById('fireFloorTbl');
  ft.innerHTML = '<div class="tbl-hd"><span class="cell" style="width:26%">楼层</span>' +
    '<span class="cell" style="flex:1">点位</span><span class="cell" style="width:30%">状态</span></div>' +
    '<div class="tbl-body">' + FIRE_FLOORS.map(f =>
      '<div class="tbl-row"><span class="cell" style="width:26%;color:#cfe3ff">' + f[0] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift">' + f[1] + '</span>' +
      '<span class="cell" style="width:30%;color:' + (f[2] ? '#ff8a93' : '#8cffc1') + '">' +
      (f[2] ? '● 1 处报警' : '● 正常') + '</span></div>').join('') + '</div>';
  document.getElementById('fireAlarmTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">级别</span><span class="cell" style="width:22%">位置</span>' +
    '<span class="cell" style="flex:1">内容</span><span class="cell" style="width:12%">时间</span>' +
    '<span class="cell" style="width:14%">操作</span></div><div class="tbl-body">' +
    ALARMS.filter(a => a[2] === '消防').map(r =>
      '<div class="tbl-row' + (r[1] === '紧急' ? ' blink' : '') + '">' +
      '<span class="cell" style="width:12%">' + lvTag(r[1]) + '</span>' +
      '<span class="cell" style="width:22%;color:#cfe3ff">' + r[3] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[4] + '</span>' +
      '<span class="cell" style="width:12%;color:#7d93bd">' + r[5] + '</span>' +
      '<span class="cell" style="width:14%"><span class="act" onclick="go(\'fire-link\')">联动</span></span></div>').join('') + '</div>';
  document.getElementById('fireChainMini').innerHTML = CHAIN.map((c, i) =>
    '<div style="display:flex;align-items:center;gap:.4vw;font-size:.5vw;padding:.3vh 0;border-bottom:1px dashed rgba(148,180,255,.1)">' +
    '<span style="width:1vw;color:#7d93bd;font-family:Bahnschrift">' + c[0] + '</span>' +
    '<span style="color:#cfe3ff">' + c[1] + '</span>' +
    '<span style="margin-left:auto;color:#8fb0d8">' + c[2] + '</span>' +
    '<span style="width:.7vw;color:#00e676">✓</span></div>').join('');
  switchFloor($$('#fireFloorTabs .tag')[0], '3F');
  drawFireFloor('fireFloorBox', '3F');
}
function drawFireFloor(id, floor) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 440', preserveAspectRatio: 'xMidYMid meet' }, null);
  svgEl('rect', { x: 10, y: 10, width: 880, height: 420, rx: 8, fill: 'rgba(6,20,48,.6)', stroke: 'rgba(0,174,255,.25)' }, svg);
  // 楼层走廊 + 房间
  svgEl('rect', { x: 60, y: 190, width: 780, height: 44, rx: 4, fill: 'rgba(0,120,255,.1)' }, svg);
  const t = svgEl('text', { x: 450, y: 216, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.55)', 'font-size': 12, 'letter-spacing': 4 }, svg);
  t.textContent = floor + '  楼  层  走  廊';
  const rooms = [
    ['电梯厅', 60, 20, 150, 160], ['东侧办公区', 220, 20, 300, 160], ['会议区', 530, 20, 150, 160],
    ['茶水间', 690, 20, 150, 160], ['西侧办公区', 60, 244, 300, 176], ['东侧办公区 B', 370, 244, 300, 176],
    ['设备间', 690, 244, 150, 176]
  ];
  rooms.forEach(([n, x, y, w, h], i) => {
    svgEl('rect', { x, y, width: w, height: h, rx: 5, fill: 'rgba(12,30,64,.7)', stroke: 'rgba(148,180,255,.18)' }, svg);
    const tt = svgEl('text', { x: x + 10, y: y + 18, fill: '#8fa8cf', 'font-size': 11 }, svg);
    tt.textContent = n;
  });
  // 探测点位
    const pts = [
    [95, 60, 'normal'], [95, 120, 'normal'], [150, 60, 'normal'],
    [270, 60, 'normal'], [340, 60, 'normal'], [410, 60, 'normal'],
    [270, 120, 'normal'], [410, 120, 'normal'],
    [565, 60, 'normal'], [620, 60, 'normal'], [565, 130, 'normal'],
    [720, 60, 'normal'], [790, 60, 'normal'], [720, 130, 'normal'],
    [120, 290, 'normal'], [200, 290, 'normal'], [280, 290, 'normal'],
    [120, 360, 'normal'], [200, 360, 'normal'], [280, 360, 'normal'],
    [420, 290, 'normal'], [500, 290, 'normal'], [580, 290, 'normal'],
    [420, 360, 'normal'], [500, 360, 'normal'],
    [720, 290, 'normal'], [790, 290, 'normal'], [720, 360, 'normal']
  ];
  // 3F 东侧烟感报警点
  if (floor === '3F') {
    const ax = 410, ay = 120;
    svgEl('circle', { cx: ax, cy: ay, r: 16, fill: 'rgba(255,77,94,.18)', stroke: '#ff4d5e', 'stroke-width': 1.4, class: 'pulse' }, svg);
    svgEl('circle', { cx: ax, cy: ay, r: 5, fill: '#ff4d5e' }, svg);
    const lab = svgEl('text', { x: ax + 22, y: ay + 4, fill: '#ff9ba3', 'font-size': 12, 'font-weight': 600 }, svg);
    lab.textContent = '烟感报警 · 0.42%obs/m';
    const line = svgEl('line', { x1: ax, y1: ay + 10, x2: 240, y2: 400, stroke: 'rgba(255,77,94,.4)', 'stroke-width': 1, 'stroke-dasharray': '4 3' }, svg);
    const tag = svgEl('text', { x: 200, y: 418, fill: 'rgba(255,140,150,.7)', 'font-size': 10 }, svg);
    tag.textContent = '← 联动视频 CAM-3F-07';
    pts.forEach(([x, y]) => {
      if (x === ax && y === ay) return;
      svgEl('circle', { cx: x, cy: y, r: 2.2, fill: 'rgba(0,212,255,.7)' }, svg);
    });
  } else {
    pts.forEach(([x, y]) => svgEl('circle', { cx: x, cy: y, r: 2.2, fill: 'rgba(0,212,255,.7)' }, svg));
  }
  // 疏散通道
  svgEl('path', { d: 'M62,212 L28,212 M28,212 L28,404 L858,404', stroke: 'rgba(0,230,118,.5)', 'stroke-width': 1.4, fill: 'none', 'stroke-dasharray': '6 4' }, svg);
  const ex = svgEl('text', { x: 120, y: 400, fill: 'rgba(0,230,118,.7)', 'font-size': 10 }, svg);
  ex.textContent = '疏散通道 → 安全出口';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_firelink():
    return r"""
function initFireLink() {
  renderChain('chainBox');
  updateChainStat();
}
function updateChainStat() {
  const done = state.chain.filter(x => x === 'ok').length;
  const st = document.getElementById('chainStat');
  if (st) st.textContent = done + ' / 8 已完成';
  const bar = document.getElementById('tlBar');
  if (bar) bar.style.width = (done / 8 * 100) + '%';
  const txt = document.getElementById('tlTxt');
  if (txt && state.chainT) txt.textContent = 'T+' + state.chainT.toFixed(1) + 's';
  const tot = document.getElementById('chainTotal');
  if (tot && done === 8) tot.textContent = (state.chainT || 0).toFixed(1) + ' 秒';
}
"""


def _init_lift():
    return r"""
function switchLift(el, k) {
  $$('#liftTabs .tag').forEach(t => t.classList.remove('on'));
  el.classList.add('on');
  state.lift = k;
  drawLiftBox('liftBox', k);
}
function initLift() {
  if (!state.lift) state.lift = 'L1';
  document.getElementById('liftList').innerHTML = LIFTS.map(l =>
    '<div class="devc' + (l[8] ? ' alarm' : '') + '" onclick="switchLift($$(\'#liftTabs .tag\')[' + (LIFTS.indexOf(l)) + '],\'' + l[0] + '\')">' +
    '<div class="hd"><span class="dot" style="background:' + (l[8] ? '#ff4d5e' : '#00e676') + '"></span>' +
    '<span class="nm">' + l[1] + '</span><span class="st">' + l[3] + '</span></div>' +
    '<div class="vv">' + l[2] + '<small>' + (l[4] === '困人' ? '困人 3 人' : l[4]) + '</small></div>' +
    '<div class="sb">运行 ' + l[6] + ' 次 · 完好 ' + l[7] + '%</div></div>').join('');
  drawLiftBox('liftBox', state.lift);
  drawLine('chLiftRun', { labels: ['0','4','8','12','16','20','24'], max: 60, series: [
    { data: [2,1,0,14,22,26,8], color: '#00d4ff', bar: true }
  ]});
  drawLine('chLiftKwh', { labels: ['一','二','三','四','五','六','日'], max: 40, series: [
    { data: [26.4, 28.2, 27.1, 31.6, 29.8, 22.4, 18.2], color: '#00e676', fill: true }
  ]});
  document.getElementById('liftMetrics').innerHTML = onlineHtml([
    ['单梯利用率', 78.4, '#00d4ff'], ['启停次数达标', 94.2, '#00e676'],
    ['平层精度', 99.1, '#00e676'], ['开门时间合规', 96.8, '#00d4ff'], ['故障率', 2.1, '#ffa940']
  ]);
}
function drawLiftBox(id, key) {
  const b = box(id); if (!b) return;
  const l = LIFTS.find(x => x[0] === key) || LIFTS[0];
  const svg = svgEl('svg', { viewBox: '0 0 780 420', preserveAspectRatio: 'xMidYMid meet' }, null);
  // 井道
  svgEl('rect', { x: 330, y: 16, width: 120, height: 388, rx: 4, fill: 'rgba(6,20,48,.75)', stroke: 'rgba(0,174,255,.35)' }, svg);
  const floors = ['10F','9F','8F','7F','6F','5F','4F','3F','2F','1F'];
  const fy = i => 30 + i * 37;
  floors.forEach((f, i) => {
    svgEl('line', { x1: 330, y1: fy(i) + 30, x2: 450, y2: fy(i) + 30, stroke: 'rgba(148,180,255,.16)' }, svg);
    const t = svgEl('text', { x: 318, y: fy(i) + 34, 'text-anchor': 'end', fill: '#7d93bd', 'font-size': 11, 'font-family': 'Bahnschrift' }, svg);
    t.textContent = f;
  });
  // 轿厢位置
  const idx = Math.max(0, floors.indexOf(l[2]));
  const cy = fy(idx) + 2;
  svgEl('rect', { x: 344, y: cy, width: 92, height: 28, rx: 3, fill: l[8] ? 'rgba(255,77,94,.28)' : 'rgba(0,212,255,.22)', stroke: l[8] ? '#ff4d5e' : '#00d4ff', 'stroke-width': 1.4 }, svg);
  const ct = svgEl('text', { x: 390, y: cy + 19, 'text-anchor': 'middle', fill: '#fff', 'font-size': 12, 'font-family': 'Bahnschrift' }, svg);
  ct.textContent = l[1].slice(0, 3);
  // 方向箭头
  if (l[3] === '上行') svgEl('path', { d: 'M470,190 L490,160 L510,190', stroke: '#00e676', 'stroke-width': 2, fill: 'none' }, svg);
  if (l[3] === '下行') svgEl('path', { d: 'M470,170 L490,200 L510,170', stroke: '#ffa940', 'stroke-width': 2, fill: 'none' }, svg);
  // 门状态
  svgEl('rect', { x: 344, y: cy, width: 44, height: 28, fill: 'rgba(10,40,90,.5)', stroke: 'rgba(148,180,255,.2)' }, svg);
  // 指标
  const right = [
    ['当前楼层', l[2]], ['运行方向', l[3]], ['运行状态', l[4]],
    ['今日运行', l[6] + ' 次'], ['完好度', l[7] + '%'], ['载重', l[8] ? '—' : '860kg / 13人']
  ];
  right.forEach((r, i) => {
    const y = 70 + i * 46;
    const k = svgEl('text', { x: 560, y, fill: '#7d93bd', 'font-size': 11 }, svg);
    k.textContent = r[0];
    const v = svgEl('text', { x: 560, y: y + 20, fill: i === 2 && l[8] ? '#ff8a93' : '#eaf6ff', 'font-size': 17, 'font-family': 'Bahnschrift' }, svg);
    v.textContent = r[1];
  });
  // 左侧轿厢内部示意
  svgEl('rect', { x: 50, y: 90, width: 220, height: 220, rx: 6, fill: 'rgba(10,30,64,.7)', stroke: 'rgba(0,212,255,.3)' }, svg);
  svgEl('rect', { x: 78, y: 118, width: 72, height: 160, rx: 3, fill: 'rgba(0,212,255,.18)', stroke: '#00d4ff' }, svg);
  svgEl('rect', { x: 168, y: 118, width: 72, height: 160, rx: 3, fill: 'rgba(0,212,255,.18)', stroke: '#00d4ff' }, svg);
  const door = svgEl('text', { x: 160, y: 300, 'text-anchor': 'middle', fill: '#7d93bd', 'font-size': 11 }, svg);
  door.textContent = l[8] ? '轿门关闭 · 困人' : '轿门关闭 · 正常';
  const inner = svgEl('text', { x: 160, y: 76, 'text-anchor': 'middle', fill: '#8fa8cf', 'font-size': 11 }, svg);
  inner.textContent = '轿厢内部 · 2.0m × 1.6m';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_liftalarm():
    return r"""
function initLiftAlarm() {
  const r0 = document.getElementById('rescue');
  if (r0) r0.innerHTML = '<div class="pill bad">救援进行中 · 3 人 · 停于 6F 平层区</div>';
  document.getElementById('rescueSteps').innerHTML = [
    ['08:36:40', '困人触发', '轿厢一键呼救 + 梯内警铃', 'ok'],
    ['08:36:44', '自动报警', '推送值班岗、物业主管、维保单位', 'ok'],
    ['08:37:02', '视频调阅', '轿厢视频自动上墙，4 宫格定位', 'ok'],
    ['08:37:30', '对讲接通', '值班岗安抚，确认 3 人无伤', 'ok'],
    ['08:38:10', '维保派单', '粤电梯维保 · 预计 12 分钟到达', 'run'],
    ['—', '现场救援', '盘车/开门，待维保到场', 'wait'],
    ['—', '事件闭环', '回填处置结果，生成复盘记录', 'wait']
  ].map(s =>
    '<div style="display:flex;align-items:center;gap:.4vw;font-size:.5vw;padding:.35vh 0;border-bottom:1px dashed rgba(148,180,255,.1)">' +
    '<span style="width:3vw;color:#7d93bd;font-family:Bahnschrift">' + s[0] + '</span>' +
    '<span style="width:4vw;color:#cfe3ff">' + s[1] + '</span>' +
    '<span style="flex:1;color:#9db4dd">' + s[2] + '</span>' +
    '<span style="color:' + (s[3] === 'ok' ? '#00e676' : s[3] === 'run' ? '#00d4ff' : '#5a6b8c') + '">' +
    (s[3] === 'ok' ? '✓' : s[3] === 'run' ? '●' : '○') + '</span></div>').join('');
  document.getElementById('rescueHist').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">时间</span><span class="cell" style="width:26%">电梯</span>' +
    '<span class="cell" style="flex:1">原因</span><span class="cell" style="width:20%">救援时长</span></div>' +
    '<div class="tbl-body">' + [
      ['11-02', '2# 客梯', '门锁接触不良', '9 分 12 秒'],
      ['10-18', '1# 货梯', '超载保护', '6 分 40 秒'],
      ['09-27', '3# 客梯', '停电停梯', '11 分 05 秒']
    ].map(r => '<div class="tbl-row"><span class="cell" style="width:22%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:26%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:20%;font-family:Bahnschrift">' + r[3] + '</span></div>').join('') + '</div>';
  drawLine('chRescue', { labels: ['一','二','三','四','五','六','日'], max: 20, series: [
    { data: [8.2, 6.4, 11.1, 7.8, 9.2, 5.6, 6.1], color: '#00e676', bar: true }
  ]});
}
"""

VIEW_FIRE = {
    'key': 'fire', 'module': 'fire', 'title': '消防总控', 'group': '消防',
    'kpis': [
        {'t': '接入点位', 'v': '82', 'u': '点', 'd': '4 回路 · 全在线', 'ac': '#00d4ff'},
        {'t': '今日火警', 'v': '1', 'u': '条', 'd': '3F 东侧烟感', 'ac': '#ff4d5e'},
        {'t': '待确认', 'v': '1', 'u': '条', 'd': '已用时 1 分 12 秒', 'ac': '#ffa940'},
        {'t': '联动就绪', 'v': '8/8', 'u': '', 'd': '预案 V2.1 · 已校验', 'ac': '#00d4ff'},
        {'t': '设施完好率', 'v': '99.6', 'u': '%', 'd': '本月巡检 18/20', 'ac': '#00e676'},
    ],
    'body': TPL_FIRE, 'init': 'initFire',
}

VIEW_FIRE_LINK = {
    'key': 'fire-link', 'module': 'fire', 'title': '应急联动', 'group': '消防',
    'kpis': None,
    'body': TPL_FIRE_LINK, 'init': 'initFireLink',
}

VIEW_LIFT = {
    'key': 'lift', 'module': 'lift', 'title': '电梯总控', 'group': '设施',
    'kpis': [
        {'t': '接入电梯', 'v': '12', 'u': '台', 'd': '6 组 · 全网关接入', 'ac': '#00d4ff'},
        {'t': '运行中', 'v': '8', 'u': '台', 'd': '待机 3 · 困人 1', 'ac': '#00e676'},
        {'t': '困人事件', 'v': '1', 'u': '起', 'd': '2# 客梯 · 救援中', 'ac': '#ff4d5e'},
        {'t': '平均救援', 'v': '8.4', 'u': '分钟', 'd': '目标 ≤ 15 分钟', 'ac': '#00d4ff'},
        {'t': '今日启停', 'v': '1,284', 'u': '次', 'd': '同比 ↓ 3.2%', 'ac': '#00d4ff'},
    ],
    'body': TPL_LIFT, 'init': 'initLift',
}

VIEW_LIFT_ALARM = {
    'key': 'lift-alarm', 'module': 'lift', 'title': '困人与安全', 'group': '设施',
    'kpis': [
        {'t': '困人事件', 'v': '1', 'u': '起', 'd': '2# 客梯 · 3 人', 'ac': '#ff4d5e'},
        {'t': '救援已用时', 'v': '02:14', 'u': '', 'd': '目标 ≤ 15 分钟', 'ac': '#ffa940'},
        {'t': '对讲通道', 'v': '1', 'u': '路', 'd': '五方对讲 · 已接通', 'ac': '#00d4ff'},
        {'t': '90 天困人', 'v': '3', 'u': '起', 'd': '平均救援 8.9 分钟', 'ac': '#00d4ff'},
    ],
    'body': TPL_LIFT_ALARM, 'init': 'initLiftAlarm',
}
