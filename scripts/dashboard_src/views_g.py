# -*- coding: utf-8 -*-
"""第二批次 C：视频 2 屏 + 充电 2 屏 + 消防 2 屏 + 平台说明 1 屏"""

TPL_CCTV_AI = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">AI 事件分类</div>
      <div class="p-extra"><span class="pill ok">识别准确率 94.2%</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnAi"></div><div id="lgAi"></div></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">算法能力</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>周界入侵</span><span>已启用 · 4 路</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>人员离岗</span><span>已启用 · 2 路</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>烟火识别</span><span>已启用 · 6 路</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>人群聚集</span><span>试点 · 2 路</span></div>
      <div class="pill" style="justify-content:space-between"><span>电梯电动车</span><span>试点 · 2 部</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.2">
    <div class="p-head"><div class="p-title">AI 事件记录</div>
      <div class="p-extra"><span class="pill bad">1 条待核</span><span class="tag" onclick="go('cctv')">视频总控 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="aiTbl"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">巡更路线</div>
      <div class="p-extra"><span class="pill ok">8 点 · 已完成 6</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="patrol"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">巡更任务</div>
      <div class="p-extra"><span class="pill warn">漏巡 1 点</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="patrolTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">AI 事件趋势</div></div>
    <div class="p-body"><div class="chart-wrap" id="chAi"></div></div>
  </div>
</div>
"""

TPL_CCTV_OPS = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">存储容量</div>
      <div class="p-extra"><span class="pill warn">可存 21 天</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnStore"></div><div id="lgStore"></div></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">NVR 状态</div></div>
    <div class="p-body" id="nvrList"></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.1">
    <div class="p-head"><div class="p-title">近 7 日在线率</div>
      <div class="p-extra"><span class="pill">目标 ≥ 95%</span><span class="pill warn">昨日 94.4%</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chOnline"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00e676"></i>在线率</span>
      <span><i style="background:#ffa940"></i>目标线 95%</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1.15">
    <div class="p-head"><div class="p-title">点位运维</div>
      <div class="p-extra"><span class="tag" onclick="toast('已批量重启离线点位（演示）')">批量重启</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="opsTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">运维工单</div>
      <div class="p-extra"><span class="pill bad">2 单待处理</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill bad" style="justify-content:space-between"><span>北门周界 #4</span><span>离线 · 待检修</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>B1 出口 #9</span><span>画面偏移</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>其余 18 路</span><span>在线</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>录像完整性</span><span>99.4%</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">存储策略</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 主码流 1080P · 24h 全录</div>
      <div>· 事件前后 30 秒加锁 90 天</div>
      <div>· 保存 ≥ 30 天（当前 21 天）</div>
      <div>· 磁盘满前 7 天预警</div>
    </div>
  </div>
</div>
"""

TPL_CHG_FEE = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日充电收入</div>
      <div class="p-extra"><span class="pill ok">￥886</span></div></div>
    <div class="p-body">
      <div class="share-body" style="flex:.9"><div class="share-donut" id="dnChgFee"></div><div id="lgChgFee"></div></div>
      <div style="display:flex;flex-direction:column;gap:.3vh;margin-top:.35vh">
        <div class="pill" style="justify-content:space-between"><span>电费收入</span><span>￥742</span></div>
        <div class="pill" style="justify-content:space-between"><span>服务费</span><span>￥144</span></div>
        <div class="pill ok" style="justify-content:space-between"><span>谷电占比</span><span>62%</span></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">负荷与电价</div>
      <div class="p-extra"><span class="pill ok">未越限</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chChgLoad"></div></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.2">
    <div class="p-head"><div class="p-title">计费规则</div>
      <div class="p-extra"><span class="pill">4 条 · 演示生效</span>
      <span class="tag" onclick="toast('充电费率变更需二次确认（演示）')">调整费率</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="chgRuleTbl"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日充电订单</div>
      <div class="p-extra"><span class="tag" onclick="go('charger')">充电总控 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="chgOrderTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分时电价策略</div>
      <div class="p-extra"><span class="pill ok">引导谷电</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>谷段 00–08</span><span>0.62 元 + 0 服务费</span></div>
      <div class="pill" style="justify-content:space-between"><span>平段 08–18</span><span>0.92 元 + 0.2</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>峰段 18–22</span><span>1.28 元 + 0.4</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>月卡包电</span><span>￥120/月 · 300kWh</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">结算口径</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 电费按分时电价，服务费固定</div>
      <div>· 电量取自桩端计量，误差 ±2%</div>
      <div>· 占位费 12 元/小时（充满后）</div>
      <div>· 本期全部为模拟账单</div>
    </div>
  </div>
</div>
"""

TPL_CHG_OPS = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">桩位利用率</div>
      <div class="p-extra"><span class="pill ok">平均 46%</span></div></div>
    <div class="p-body" id="chgUtil"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">运营 KPI</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">今日充电次数</span><span class="v">38 次</span></div>
      <div class="kv"><span class="k">平均单次电量</span><span class="v">26.4 kWh</span></div>
      <div class="kv"><span class="k">平均时长</span><span class="v">2.4 h</span></div>
      <div class="kv"><span class="k">翻台率</span><span class="v">3.8 次/桩</span></div>
      <div class="kv"><span class="k">占位费</span><span class="v" style="color:#8cffc1">￥96</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1">
    <div class="p-head"><div class="p-title">桩位状态</div>
      <div class="p-extra"><span class="pill ok">8 可用 · 1 充电中 · 1 故障</span>
      <span class="tag" onclick="toast('已下发远程重启（演示）')">重启故障桩</span></div></div>
    <div class="p-body"><div class="devcards" id="chgOpsDeck" style="grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(2,1fr)"></div></div>
  </div>
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">安全事件</div>
      <div class="p-extra"><span class="pill warn">2 条</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="chgSafeTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">故障与离线</div>
      <div class="p-extra"><span class="pill bad">1 台故障</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill bad" style="justify-content:space-between"><span>C-05</span><span>通讯中断 2h</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>C-08</span><span>枪锁异常</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>其余 8 台</span><span>正常</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>安全告警</span><span>0</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">运维提示</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 充电中禁止拔枪，桩端已互锁</div>
      <div>· 起火时联动断电 + 消防联动</div>
      <div>· 故障桩自动置为不可用并提示</div>
      <div>· 本期为演示数据</div>
    </div>
  </div>
</div>
"""

TPL_FIRE_WATER = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">水源与压力</div>
      <div class="p-extra"><span class="pill ok">全部正常</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">消防水池液位</span><span class="v">3.82 m / 4.2 m</span></div>
      <div class="kv"><span class="k">屋顶水箱</span><span class="v">1.86 m / 2.0 m</span></div>
      <div class="kv"><span class="k">最不利点压力</span><span class="v" style="color:#8cffc1">0.28 MPa</span></div>
      <div class="kv"><span class="k">稳压泵</span><span class="v">1 运 1 备</span></div>
      <div class="kv"><span class="k">气压罐</span><span class="v">0.42 MPa</span></div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">阀门状态</div></div>
    <div class="p-body" id="valveList"></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.3">
    <div class="p-head"><div class="p-title">消防水系统示意</div>
      <div class="p-extra"><span class="pill ok">联动就绪</span><span class="pill">喷淋 1,286 点</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="fireWater"></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">消防电源</div>
      <div class="p-extra"><span class="pill ok">双电源自动切换</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="powerTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">常开防火门</div>
      <div class="p-extra"><span class="pill ok">12 / 12 在位</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="fdTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">联动动作</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>火警 → 门禁释放</span><span>已配置</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>火警 → 电梯迫降</span><span>已配置</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>火警 → 常开门释放</span><span>已配置</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>火警 → 排烟启动</span><span>已配置</span></div>
    </div>
  </div>
</div>
"""

TPL_FIRE_DUTY = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日值班</div>
      <div class="p-extra"><span class="pill ok">双人双岗</span></div></div>
    <div class="p-body" id="dutyList"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">持证情况</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">值班人员</span><span class="v">6 人</span></div>
      <div class="kv"><span class="k">持证（初级）</span><span class="v">6 人</span></div>
      <div class="kv"><span class="k">持证（中级）</span><span class="v">2 人</span></div>
      <div class="kv"><span class="k">证件到期</span><span class="v" style="color:#ffd59a">1 人 · 3 个月</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.2">
    <div class="p-head"><div class="p-title">巡检计划</div>
      <div class="p-extra"><span class="pill ok">完成率 92%</span>
      <span class="tag" onclick="toast('巡检任务已重新派发（演示）')">重新派发</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="inspTbl"></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">巡检完成趋势</div></div>
    <div class="p-body"><div class="chart-wrap" id="chInsp"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">交接班记录</div>
      <div class="p-extra"><span class="pill">今日 2 班</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="shiftTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">值班要点</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 报警 60 秒内确认，5 分钟内到场</div>
      <div>· 每 2 小时巡检一次重点部位</div>
      <div>· 交接班须双方签字</div>
      <div>· 记录保存 ≥ 1 年</div>
    </div>
  </div>
</div>
"""

TPL_PLAT_ABOUT = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">平台定位</div></div>
    <div class="p-body" style="gap:.4vh;font-size:.48vw;color:#a9c2e6;line-height:1.95">
      <div>面向<b style="color:#eaf6ff">单体楼宇 / 园区</b>的物业侧能源与设施管理平台，覆盖九大业务模块 + 一个公共底座。</div>
      <div>本期为<b style="color:#ffd59a">演示级</b>交付：数据全部模拟，不接真实设备、不做真实扣费、不与第三方联调。</div>
      <div>接口按预留契约设计，后续接入只需替换数据源，不改页面结构。</div>
    </div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">交付边界</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 九模块：能源 / 消防 / 电梯 / 空调 / 污水 / 门禁 / 视频 / 充电 / 车库</div>
      <div>· 公共底座：设备台账 / 工单巡检 / 报表上报 / 角色权限</div>
      <div>· 不含：财务记账、真实计费、视频 AI 训练</div>
      <div>· 批次：P0 → P1 → P2</div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.45">
    <div class="p-head"><div class="p-title">平台架构</div>
      <div class="p-extra"><span class="pill">四层</span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="arch"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">模块清单</div>
      <div class="p-extra"><span class="pill">9 + 1</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="modTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">接口预留</div>
      <div class="p-extra"><span class="pill">20 个契约</span></div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 消防主机：品牌型号 + 协议待定（卡点）</div>
      <div>· 电梯：是否有物联网网关（卡点）</div>
      <div>· 空调 BA：江森 / 霍尼 / 西门子 / 国产（卡点）</div>
      <div>· 停车系统：能否开接口（卡点）</div>
      <div>· 其余按 HTTP / MQTT / Modbus 预留</div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">版本</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">当前版本</span><span class="v">V1.0 · 演示版</span></div>
      <div class="kv"><span class="k">视图数</span><span class="v">45 屏</span></div>
      <div class="kv"><span class="k">数据口径</span><span class="v">全部模拟</span></div>
      <div class="kv"><span class="k">技术栈</span><span class="v">原生 HTML/CSS/JS</span></div>
    </div>
  </div>
</div>
"""


def _init_cctv_ai():
    return r"""
function initCctvAi() {
  drawDonut('dnAi', [['周界入侵', 18, '#ff4d5e'], ['烟火识别', 6, '#ffa940'],
    ['人员离岗', 4, '#00d4ff'], ['人群聚集', 2, '#7c4dff']], { center: '30', unit: '次/周' });
  document.getElementById('lgAi').innerHTML = legendHtml([['周界入侵', 18, '#ff4d5e'], ['烟火识别', 6, '#ffa940'],
    ['人员离岗', 4, '#00d4ff'], ['人群聚集', 2, '#7c4dff']]);
  document.getElementById('aiTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:10%">时间</span><span class="cell" style="width:18%">点位</span>' +
    '<span class="cell" style="width:16%">算法</span><span class="cell" style="flex:1">说明</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['13:42', '北门周界 #4', '周界入侵', '人形越界 · 置信 0.86', '待核'],
     ['11:08', 'B1 车库 #9', '人员离岗', '消防通道停留 > 3min', '已核'],
     ['09:26', '3F 走廊 #2', '烟火识别', '疑似烟雾 · 复核为蒸汽', '误报'],
     ['08:14', '1F 大堂 #1', '人群聚集', '12 人聚集 > 2min', '已核'],
     ['07:36', 'B1 出口 #9', '人员离岗', '岗亭无人 8min', '已核']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:10%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '待核' ? '#ffd59a' : r[4] === '误报' ? '#7d93bd' : '#8cffc1') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawPatrol('patrol');
  document.getElementById('patrolTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:22%">点位</span><span class="cell" style="width:18%">计划</span>' +
    '<span class="cell" style="flex:1">实到</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['1F 大堂', '08:00', '07:58', '已巡'], ['B1 车库', '09:00', '09:04', '已巡'],
     ['北门周界', '10:00', '—', '漏巡'], ['3F 走廊', '11:00', '11:02', '已巡'],
     ['B2 设备层', '12:00', '12:06', '已巡'], ['屋顶水箱', '13:00', '13:08', '已巡']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:22%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;font-family:Bahnschrift;color:#8fb0d8">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '漏巡' ? '#ff8a93' : '#8cffc1') + '">' + r[3] + '</span></div>').join('') + '</div>';
  drawLine('chAi', { labels: ['一','二','三','四','五','六','日'], max: 10, series: [
    { data: [4, 3, 6, 5, 4, 3, 5], color: '#00d4ff', bar: true }
  ]});
}
function drawPatrol(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 360', preserveAspectRatio: 'xMidYMid meet' }, null);
  const pts = [[120, 90, '1F 大堂', 1], [300, 70, 'B1 车库', 1], [520, 96, '北门周界', 0],
    [700, 88, '3F 走廊', 1], [780, 220, 'B2 设备层', 1], [520, 258, '屋顶水箱', 1],
    [290, 250, '充电站', 1], [110, 238, '污水站', 1]];
  for (let i = 0; i < pts.length - 1; i++) {
    svgEl('line', { x1: pts[i][0], y1: pts[i][1], x2: pts[i + 1][0], y2: pts[i + 1][1],
      stroke: 'rgba(0,212,255,.35)', 'stroke-width': 1.4, 'stroke-dasharray': '6 5' }, svg);
  }
  // 闭合回起点
  svgEl('line', { x1: pts[pts.length - 1][0], y1: pts[pts.length - 1][1], x2: pts[0][0], y2: pts[0][1],
    stroke: 'rgba(0,212,255,.35)', 'stroke-width': 1.4, 'stroke-dasharray': '6 5' }, svg);
  pts.forEach(([x, y, n, ok], idx) => {
    svgEl('circle', { cx: x, cy: y, r: 13, fill: ok ? 'rgba(0,230,118,.18)' : 'rgba(255,77,94,.2)',
      stroke: ok ? '#00e676' : '#ff4d5e', 'stroke-width': 1.4 }, svg);
    const t = svgEl('text', { x, y: y + 4, 'text-anchor': 'middle', fill: ok ? '#8cffc1' : '#ff8a93', 'font-size': 11 }, svg);
    t.textContent = idx === 0 ? '起' : (ok ? '✓' : '✕');
    const lb = svgEl('text', { x: x + 20, y: y + 46, 'text-anchor': 'middle', fill: '#8fb0d8', 'font-size': 11 }, svg);
    lb.textContent = n;
  });
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_cctv_ops():
    return r"""
function initCctvOps() {
  drawDonut('dnStore', [['已用', 72, '#00d4ff'], ['剩余', 28, '#00e676']], { center: '21', unit: '天可存' });
  document.getElementById('lgStore').innerHTML = legendHtml([['已用 7.2TB', 72, '#00d4ff'], ['剩余 2.8TB', 28, '#00e676']]);
  document.getElementById('nvrList').innerHTML = onlineHtml([
    ['NVR-01', 96, '#00e676'], ['NVR-02', 92, '#00d4ff'], ['NVR-03', 88, '#00d4ff']
  ]);
  drawLine('chOnline', { labels: ['一','二','三','四','五','六','日'], max: 100, min: 90, threshold: { value: 95, label: '目标 95%' }, series: [
    { data: [96.4, 98.2, 97.6, 95.8, 98.4, 96.2, 94.4], color: '#00e676', width: 2.2, endLabel: '94.4' }
  ]});
  document.getElementById('opsTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">点位</span><span class="cell" style="width:14%">ip</span>' +
    '<span class="cell" style="width:14%">码流</span><span class="cell" style="flex:1">存储</span>' +
    '<span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['1F 大堂 #1', '10.0.1.11', '1080P', '14 天', '在线'],
     ['3F 走廊 #2', '10.0.1.22', '1080P', '18 天', '在线'],
     ['北门周界 #4', '10.0.3.44', '1080P', '—', '离线'],
     ['B1 车库 #8', '10.0.5.18', '720P', '22 天', '在线'],
     ['B1 出口 #9', '10.0.5.19', '1080P', '16 天', '偏移']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:14%;font-family:Bahnschrift;color:#7d93bd">' + r[1] + '</span>' +
      '<span class="cell" style="width:14%;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[4] === '在线' ? '#8cffc1' : r[4] === '偏移' ? '#ffd59a' : '#ff8a93') + '">' + r[4] + '</span></div>').join('') + '</div>';
}
"""


def _init_chg_fee():
    return r"""
function initChgFee() {
  drawDonut('dnChgFee', [['电费', 742, '#00d4ff'], ['服务费', 144, '#00e676']], { center: '886', unit: '元' });
  document.getElementById('lgChgFee').innerHTML = legendHtml([['电费 ￥742', 742, '#00d4ff'], ['服务费 ￥144', 144, '#00e676']]);
  drawLine('chChgLoad', { labels: ['0','4','8','12','16','20','24'], max: 260, threshold: { value: 220, label: '配电限值 220kW' }, series: [
    { data: [86, 142, 68, 42, 56, 198, 124], color: '#00d4ff', fill: true, width: 1.8 }
  ]});
  document.getElementById('chgRuleTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:20%">时段</span><span class="cell" style="width:26%">费率</span>' +
    '<span class="cell" style="flex:1">说明</span><span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['谷段 00–08', '0.62 元/kWh', '服务费 0 元 · 引导夜间充', '生效'],
     ['平段 08–18', '0.92 元/kWh', '服务费 0.20 元/kWh', '生效'],
     ['峰段 18–22', '1.28 元/kWh', '服务费 0.40 元/kWh · 抑制', '生效'],
     ['占位费', '12 元/小时', '充满后 30 分钟起算', '生效'],
     ['月卡包电', '120 元/月', '含 300 kWh，超出按谷段', '待确认']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:20%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:26%;font-family:Bahnschrift;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[3] === '生效' ? '#8cffc1' : '#ffd59a') + '">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('chgOrderTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:10%">时间</span><span class="cell" style="width:14%">桩</span>' +
    '<span class="cell" style="width:16%">电量</span><span class="cell" style="flex:1">金额</span>' +
    '<span class="cell" style="width:14%">支付</span></div><div class="tbl-body">' +
    [['13:20', 'C-02', '32.6 kWh', '￥24.80', '微信'],
     ['12:48', 'C-06', '18.4 kWh', '￥15.60', '微信'],
     ['11:02', 'C-09', '42.8 kWh', '￥36.20', '支付宝'],
     ['09:36', 'C-01', '26.2 kWh', '￥21.40', '月卡'],
     ['08:14', 'C-04', '12.6 kWh', '￥11.20', '微信']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:10%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:14%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#8ff0c1">' + r[3] + '</span>' +
      '<span class="cell" style="width:14%;color:#8fb0d8">' + r[4] + '</span></div>').join('') + '</div>';
}
"""


def _init_chg_ops():
    return r"""
function initChgOps() {
  document.getElementById('chgUtil').innerHTML = onlineHtml([
    ['C-01', 52, '#00d4ff'], ['C-02', 68, '#00d4ff'], ['C-03', 24, '#4fc3f7'],
    ['C-04', 46, '#00d4ff'], ['C-05', 0, '#ff4d5e'], ['C-06', 38, '#4fc3f7']
  ]);
  const st = [['C-01', '充电中', 46], ['C-02', '充电中', 72], ['C-03', '空闲', 0],
    ['C-04', '空闲', 0], ['C-05', '故障', 0], ['C-06', '充电中', 38],
    ['C-07', '空闲', 0], ['C-08', '充电中', 54], ['C-09', '空闲', 0], ['C-10', '空闲', 0]];
  const deck = document.getElementById('chgOpsDeck');
  deck.innerHTML = st.map(function (c) {
    const bad = c[1] === '故障';
    const run = c[1] === '充电中';
    return '<div class="devc' + (bad ? ' alarm' : '') + '" onclick="toast(\'' + c[0] + ' · ' + c[1] + '（演示）\')">' +
      '<div class="hd"><span class="dot" style="background:' +
      (bad ? '#ff4d5e' : run ? '#00e676' : '#4a5c7d') + '"></span><span class="nm">' + c[0] + '</span>' +
      '<span class="st">' + (run ? '充电' : bad ? '故障' : '空闲') + '</span></div>' +
      '<div class="vv">' + (run ? c[2] + '<small>%</small>' : bad ? '—' : '0<small>kW</small>') + '</div>' +
      '<div class="sb">' + (run ? '充电进度' : bad ? '通讯中断' : '可用 · 待充电') + '</div></div>';
  }).join('');
  document.getElementById('chgSafeTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">时间</span><span class="cell" style="width:14%">桩</span>' +
    '<span class="cell" style="flex:1">事件</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['12:36', 'C-08', '枪锁异常 · 已自动锁止', '已处理'],
     ['10:04', 'C-05', '通讯中断 · 置为不可用', '待检修'],
     ['07:22', 'C-02', '充电中拔枪尝试 · 已互锁', '已处理']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:12%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:14%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '待检修' ? '#ffd59a' : '#8cffc1') + '">' + r[3] + '</span></div>').join('') + '</div>';
}
"""


def _init_fire_water():
    return r"""
function initFireWater() {
  document.getElementById('valveList').innerHTML = onlineHtml([
    ['主控阀', 100, '#00e676'], ['分区阀 ×6', 96, '#00e676'], ['水泵接合器', 100, '#00e676']
  ]);
  drawFireWater('fireWater');
  document.getElementById('powerTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:26%">回路</span><span class="cell" style="width:22%">主电</span>' +
    '<span class="cell" style="flex:1">备电</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['消防主机', 'AC 220V', '蓄电池 92%', '正常'],
     ['喷淋泵', '市电 I', '市电 II', '正常'],
     ['排烟机', '市电 I', '柴油机组', '正常'],
     ['应急照明', '市电', 'EPS 86%', '正常']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:26%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:22%;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:#8cffc1">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('fdTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:26%">门位</span><span class="cell" style="width:18%">状态</span>' +
    '<span class="cell" style="flex:1">释放</span></div><div class="tbl-body">' +
    [['3F 东消防门', '常开 · 在位', '火警自动释放'],
     ['3F 西消防门', '常开 · 在位', '火警自动释放'],
     ['4F 东消防门', '常开 · 在位', '火警自动释放'],
     ['B1 车库门', '常闭 · 在位', '火警联动断电']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:26%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#8cffc1">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[2] + '</span></div>').join('') + '</div>';
}
function drawFireWater(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 380', preserveAspectRatio: 'xMidYMid meet' }, null);
  const N = (x, y, w, h, t, col) => {
    svgEl('rect', { x, y, width: w, height: h, rx: 5, fill: col + '22', stroke: col, 'stroke-width': 1.2 }, svg);
    const tt = svgEl('text', { x: x + w / 2, y: y + h / 2 + 4, 'text-anchor': 'middle', fill: '#dcebff', 'font-size': 12 }, svg);
    tt.textContent = t;
  };
  N(40, 150, 120, 60, '消防水池 3.82m', '#00d4ff');
  N(40, 40, 120, 56, '屋顶水箱 1.86m', '#00d4ff');
  N(220, 130, 110, 56, '喷淋泵 1运1备', '#00e676');
  N(220, 210, 110, 56, '消火栓泵', '#00e676');
  N(390, 120, 130, 56, '湿式报警阀', '#ffa940');
  N(390, 210, 130, 56, '稳压泵组', '#ffa940');
  N(580, 60, 260, 90, '喷淋管网 · 1,286 点', '#00d4ff');
  N(580, 180, 260, 76, '消火栓 96 个', '#00d4ff');
  N(580, 282, 260, 56, '末端试水 / 最不利点 0.28MPa', '#00e676');
  const A = (x1, y1, x2, y2, c, d) => svgEl('path', { d: 'M' + x1 + ' ' + y1 + 'L' + x2 + ' ' + y2, stroke: c || 'rgba(0,212,255,.5)', 'stroke-width': 1.6, 'stroke-dasharray': d || '' }, svg);
  A(100, 96, 100, 150); A(160, 180, 220, 168); A(160, 180, 220, 238);
  A(330, 158, 390, 148); A(330, 238, 390, 238); A(455, 120, 580, 105); A(455, 148, 580, 216);
  A(455, 238, 580, 216); A(520, 216, 580, 310); A(520, 105, 580, 310);
  const lg = svgEl('text', { x: 450, y: 368, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.55)', 'font-size': 11, 'letter-spacing': 2 }, svg);
  lg.textContent = '虚线 = 联动管路　全部压力与液位为演示数据';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_fire_duty():
    return r"""
function initFireDuty() {
  document.getElementById('dutyList').innerHTML =
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.4vw">' +
    [['白班 08–20', '韦*成 · 李*'], ['夜班 20–08', '黄* · 陆*']].map(x =>
      '<div style="padding:.6vh .5vw;border-radius:6px;background:rgba(16,38,86,.6);border:1px solid rgba(0,212,255,.22)">' +
      '<div style="font-size:.44vw;color:#7d93bd">' + x[0] + '</div>' +
      '<div style="font-size:.52vw;color:#eaf6ff;margin-top:.3vh">' + x[1] + '</div></div>').join('') + '</div>' +
    '<div style="margin-top:.8vh;display:flex;flex-direction:column;gap:.3vh">' +
    '<div class="pill ok" style="justify-content:space-between"><span>当前在岗</span><span>2 人</span></div>' +
    '<div class="pill ok" style="justify-content:space-between"><span>消防主机值守</span><span>已确认</span></div>' +
    '<div class="pill warn" style="justify-content:space-between"><span>今日报警确认</span><span>1 条 · 62 秒</span></div></div>';
  document.getElementById('inspTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:20%">部位</span><span class="cell" style="width:14%">频次</span>' +
    '<span class="cell" style="width:16%">上次</span><span class="cell" style="flex:1">责任人</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['消防主机', '2h', '13:00', '韦*成', '已巡'],
     ['泵房', '2h', '12:40', '李*', '已巡'],
     ['屋顶水箱', '1 次/日', '13:08', '李*', '已巡'],
     ['常开防火门', '1 次/日', '11:20', '陆*', '已巡'],
     ['疏散通道', '1 次/日', '10:30', '黄*', '已巡'],
     ['电动车充电区', '2h', '—', '陆*', '待巡']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:20%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:14%;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '待巡' ? '#ffd59a' : '#8cffc1') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawLine('chInsp', { labels: ['一','二','三','四','五','六','日'], max: 100, series: [
    { data: [96, 100, 92, 96, 88, 92, 92], color: '#00d4ff', fill: true, width: 1.6 },
    { data: [90, 90, 90, 90, 90, 90, 90], color: '#ffa940', dash: true, width: 1.1 }
  ]});
  document.getElementById('shiftTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">时间</span><span class="cell" style="width:16%">班次</span>' +
    '<span class="cell" style="flex:1">交接要点</span></div><div class="tbl-body">' +
    [['08:00', '夜 → 白', '主机无新报警 · 泵房正常'],
     ['20:00', '白 → 夜', '13:42 周界误报已核 · 待巡 1 项']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:16%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span></div>').join('') + '</div>';
}
"""


def _init_plat_about():
    return r"""
function initPlatAbout() {
  drawArch('arch');
  const mods = ['能源管理', '消防管理', '电梯管理', '空调管理', '污水管理',
    '门禁管理', '视频监控', '充电管理', '车库管理', '公共底座'];
  document.getElementById('modTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">序号</span><span class="cell" style="flex:1">模块</span>' +
    '<span class="cell" style="width:22%">需求数</span></div><div class="tbl-body">' +
    mods.map((m, i) => '<div class="tbl-row"><span class="cell" style="width:16%;color:#7d93bd">' + String(i + 1).padStart(2, '0') + '</span>' +
      '<span class="cell" style="flex:1;color:#cfe3ff">' + m + '</span>' +
      '<span class="cell" style="width:22%;font-family:Bahnschrift;color:#8fb0d8">' +
      [6, 8, 5, 5, 5, 5, 5, 5, 6, 12][i] + ' 条</span></div>').join('') + '</div>';
}
function drawArch(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 900 400', preserveAspectRatio: 'xMidYMid meet' }, null);
  const L = (y, label, items, col) => {
    svgEl('rect', { x: 30, y, width: 840, height: 74, rx: 8, fill: col + '14', stroke: col + '55', 'stroke-width': 1 }, svg);
    const t = svgEl('text', { x: 46, y: y + 26, fill: col, 'font-size': 12, 'letter-spacing': 1 }, svg);
    t.textContent = label;
    items.forEach((it, i) => {
      const n = items.length, gap = 790 / n, iw = gap - 8;
      const x = 96 + i * gap;
      svgEl('rect', { x, y: y + 30, width: iw, height: 30, rx: 4, fill: 'rgba(10,26,58,.85)', stroke: col + '66' }, svg);
      const tt = svgEl('text', { x: x + iw / 2, y: y + 50, 'text-anchor': 'middle', fill: '#cfe3ff', 'font-size': 10 }, svg);
      tt.textContent = it;
    });
  };
  L(16, '展 示 层', ['大屏 45 屏', 'PC 四角色', '小程序入口', '移动端入口', '扫码巡检入口'], '#00d4ff');
  L(108, '业 务 层', ['能源', '消防', '电梯', '空调', '污水', '门禁', '视频', '充电', '车库', '底座'], '#00e676');
  L(200, '能 力 层', ['工单调度', '告警联动', '报表引擎', '权限矩阵', '计费模拟', '碳排核算'], '#ffa940');
  L(292, '接 入 层', ['Modbus', 'BACnet', 'MQTT', 'HTTP / API', 'OPC UA'], '#7c4dff');
  const lg = svgEl('text', { x: 450, y: 390, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.5)', 'font-size': 11, 'letter-spacing': 2 }, svg);
  lg.textContent = '接入层全部为契约预留，本期未联调真实设备';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


VIEW_CCTV_AI = {
    'key': 'cctv-ai', 'module': 'cctv', 'title': 'AI 与巡更', 'group': '安全',
    'kpis': [
        {'t': 'AI 点位', 'v': '14', 'u': '路', 'd': '5 类算法', 'ac': '#00d4ff'},
        {'t': '识别准确', 'v': '94.2', 'u': '%', 'd': '误报 1 次/日', 'ac': '#00e676'},
        {'t': '事件/周', 'v': '30', 'u': '次', 'd': '周界最多 18', 'ac': '#ffa940'},
        {'t': '巡更完成', 'v': '6/8', 'u': '点', 'd': '漏巡 1 点', 'ac': '#ffa940'},
    ],
    'body': TPL_CCTV_AI, 'init': 'initCctvAi',
}

VIEW_CCTV_OPS = {
    'key': 'cctv-ops', 'module': 'cctv', 'title': '存储与运维', 'group': '安全',
    'kpis': [
        {'t': '在线率', 'v': '94.4', 'u': '%', 'd': '22 路在线 20', 'ac': '#ffa940'},
        {'t': '存储容量', 'v': '10', 'u': 'TB', 'd': '已用 72%', 'ac': '#00d4ff'},
        {'t': '可存天数', 'v': '21', 'u': '天', 'd': '目标 ≥ 30', 'ac': '#ffa940'},
        {'t': '录像完整', 'v': '99.4', 'u': '%', 'd': '缺失 0.6%', 'ac': '#00e676'},
    ],
    'body': TPL_CCTV_OPS, 'init': 'initCctvOps',
}

VIEW_CHG_FEE = {
    'key': 'charger-fee', 'module': 'charger', 'title': '计费与负荷', 'group': '能源',
    'kpis': [
        {'t': '今日收入', 'v': '886', 'u': '元', 'd': '电费 742 · 服务 144', 'ac': '#00e676'},
        {'t': '订单数', 'v': '38', 'u': '单', 'd': '客单价 23.3 元', 'ac': '#00d4ff'},
        {'t': '谷电占比', 'v': '62', 'u': '%', 'd': '引导有效', 'ac': '#00e676'},
        {'t': '峰值负荷', 'v': '198', 'u': 'kW', 'd': '限值 220 未越限', 'ac': '#00d4ff'},
    ],
    'body': TPL_CHG_FEE, 'init': 'initChgFee',
}

VIEW_CHG_OPS = {
    'key': 'charger-ops', 'module': 'charger', 'title': '运营与安全', 'group': '能源',
    'kpis': [
        {'t': '桩位', 'v': '10', 'u': '台', 'd': '8 可用 · 1 充电中 1 故障', 'ac': '#00d4ff'},
        {'t': '利用率', 'v': '46', 'u': '%', 'd': '日均 3.8 次/桩', 'ac': '#00e676'},
        {'t': '今日充电', 'v': '38', 'u': '次', 'd': '电量 1,003 kWh', 'ac': '#00d4ff'},
        {'t': '安全事件', 'v': '2', 'u': '条', 'd': '已处理 1 · 待检修 1', 'ac': '#ffa940'},
    ],
    'body': TPL_CHG_OPS, 'init': 'initChgOps',
}

VIEW_FIRE_WATER = {
    'key': 'fire-water', 'module': 'fire', 'title': '水系统与电源门', 'group': '安全',
    'kpis': [
        {'t': '水池液位', 'v': '3.82', 'u': 'm', 'd': '容量 4.2m', 'ac': '#00e676'},
        {'t': '最不利压力', 'v': '0.28', 'u': 'MPa', 'd': '标准 ≥ 0.25', 'ac': '#00e676'},
        {'t': '喷淋点数', 'v': '1,286', 'u': '点', 'd': '全部在线', 'ac': '#00d4ff'},
        {'t': '常开防火门', 'v': '12/12', 'u': '', 'd': '全部在位', 'ac': '#00e676'},
    ],
    'body': TPL_FIRE_WATER, 'init': 'initFireWater',
}

VIEW_FIRE_DUTY = {
    'key': 'fire-duty', 'module': 'fire', 'title': '值班与巡检', 'group': '安全',
    'kpis': [
        {'t': '在岗', 'v': '2', 'u': '人', 'd': '双人双岗', 'ac': '#00e676'},
        {'t': '持证人数', 'v': '6', 'u': '人', 'd': '中级 2 人', 'ac': '#00d4ff'},
        {'t': '巡检完成', 'v': '92', 'u': '%', 'd': '待巡 1 项', 'ac': '#ffa940'},
        {'t': '报警确认', 'v': '62', 'u': '秒', 'd': '要求 ≤ 60', 'ac': '#ffa940'},
    ],
    'body': TPL_FIRE_DUTY, 'init': 'initFireDuty',
}

VIEW_PLAT_ABOUT = {
    'key': 'plat-about', 'module': 'plat', 'title': '平台说明', 'group': '平台',
    'kpis': [
        {'t': '业务模块', 'v': '9', 'u': '个', 'd': '公共底座 1 个', 'ac': '#00d4ff'},
        {'t': '需求条目', 'v': '62', 'u': '条', 'd': 'P0 23 / P1 28 / P2 11', 'ac': '#00d4ff'},
        {'t': '接入设备', 'v': '57', 'u': '台', 'd': '摸底清单', 'ac': '#00d4ff'},
        {'t': '接口预留', 'v': '20', 'u': '个', 'd': '4 个卡点待定', 'ac': '#ffa940'},
    ],
    'body': TPL_PLAT_ABOUT, 'init': 'initPlatAbout',
}
