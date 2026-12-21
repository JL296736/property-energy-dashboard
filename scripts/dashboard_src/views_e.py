# -*- coding: utf-8 -*-
"""第二批次 A：能源 3 屏 + 车库 2 屏 + 电梯 1 屏"""

TPL_E_ANALYSIS = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分项能耗占比</div>
      <div class="p-extra"><span class="pill">本月 428,600 kWh</span></div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnAna"></div><div id="lgAna"></div></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">同比与环比</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>同比去年</span><span>↓ 4.8%</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>环比上月</span><span>↓ 2.1%</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>单位面积能耗</span><span>18.6 kWh/㎡</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>行业均值对比</span><span>优于 12.4%</span></div>
      <div style="margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:.35vw">
        <div style="padding:.5vh .4vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">
          <div style="font-size:.44vw;color:#7d93bd">峰值负荷</div>
          <div style="font-family:Bahnschrift;font-size:.78vw;color:#eaf6ff">512 kW</div></div>
        <div style="padding:.5vh .4vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">
          <div style="font-size:.44vw;color:#7d93bd">负荷率</div>
          <div style="font-family:Bahnschrift;font-size:.78vw;color:#eaf6ff">78.4 %</div></div>
      </div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.45">
    <div class="p-head"><div class="p-title">24 小时能耗与基线</div>
      <div class="p-extra"><span class="tag on" onclick="toast('已切换为实际-基线对比（演示）')">对比基线</span>
      <span class="pill ok">今日节电 1,842 kWh</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chAna"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00d4ff"></i>实际</span>
      <span><i style="background:#7c4dff"></i>基线</span><span><i style="background:#00e676"></i>预测</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">近 7 日分项用电</div>
      <div class="p-extra"><span class="tag" onclick="go('energy-bill')">计费 →</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chAnaDay"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">节能措施排行</div>
      <div class="p-extra"><span class="pill">TOP6 · kWh</span></div></div>
    <div class="p-body" id="rankAna"></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">能耗异常点</div>
      <div class="p-extra"><span class="pill bad">3 处</span></div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="pill bad" style="justify-content:space-between"><span>3F 空调末端</span><span>夜间未关 4.2h</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>B1 照明</span><span>白天常亮</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>T3 分表</span><span>读数跳变 2 次</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>其余 42 只表</span><span>曲线正常</span></div>
    </div>
  </div>
</div>
"""

TPL_E_DEMAND = r"""
<div class="col-left">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">实时需量</div>
      <div class="p-extra"><span class="pill warn">接近阈值</span></div></div>
    <div class="p-body">
      <div style="position:relative;height:16vh;display:flex"><div class="chart-wrap" id="gDemand" style="flex:1;min-height:0"></div></div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:.3vw;margin-top:.4vh">
        <div style="padding:.4vh .4vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">
          <div style="font-size:.44vw;color:#7d93bd">本月最大需量</div>
          <div style="font-family:Bahnschrift;font-size:.74vw;color:#ffa940">512 kW</div></div>
        <div style="padding:.4vh .4vw;border-radius:5px;background:rgba(16,38,86,.6);border:1px solid rgba(148,180,255,.14)">
          <div style="font-size:.44vw;color:#7d93bd">申报需量</div>
          <div style="font-family:Bahnschrift;font-size:.74vw;color:#eaf6ff">520 kW</div></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">削峰策略</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>空调轮询降载</span><span>已启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>充电桩限功率</span><span>已启用</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>非关键照明关断</span><span>待确认</span></div>
      <div class="pill" style="justify-content:space-between"><span>储能放电</span><span>本期无储能</span></div>
      <div style="margin-top:auto"><span class="mbtn no" style="display:block;text-align:center" onclick="toast('削峰预案已模拟执行（演示，仅记录）')">模拟削峰</span></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.4">
    <div class="p-head"><div class="p-title">15 分钟需量曲线</div>
      <div class="p-extra"><span class="pill">阈值 520 kW</span><span class="pill bad">越限 1 次</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chDemand2"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">需量事件</div>
      <div class="p-extra"><span class="tag" onclick="go('energy-analysis')">能耗分析 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="demandTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分时段需量占比</div>
      <div class="p-extra"><span class="pill">尖峰 2h 最贵</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chDemandTou"></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">越限代价测算</div></div>
    <div class="p-body" style="gap:.4vh">
      <div class="kv"><span class="k">超容单价</span><span class="v">38 元/kW·月</span></div>
      <div class="kv"><span class="k">本次若越限</span><span class="v" style="color:#ff8a93">+￥1,216</span></div>
      <div class="kv"><span class="k">削峰可降</span><span class="v" style="color:#8cffc1">约 46 kW</span></div>
      <div class="kv"><span class="k">年化收益</span><span class="v" style="color:#8cffc1">约 ￥2.1 万</span></div>
      <div style="margin-top:auto"><div class="pill" style="display:block;text-align:center;padding:.45vh">金额为模拟测算，不进财务系统</div></div>
    </div>
  </div>
</div>
"""

TPL_E_BILL = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">本月电费结构</div>
      <div class="p-extra"><span class="pill">合计 ￥286,400</span></div></div>
    <div class="p-body">
      <div class="share-body" style="flex:.9">
        <div class="share-donut" id="dnBill"></div><div id="lgBill"></div></div>
      <div style="display:flex;flex-direction:column;gap:.3vh;margin-top:.3vh">
        <div class="pill" style="justify-content:space-between"><span>尖峰 2h</span><span>￥62,180</span></div>
        <div class="pill" style="justify-content:space-between"><span>高峰 4h</span><span>￥98,640</span></div>
        <div class="pill" style="justify-content:space-between"><span>平段 8h</span><span>￥86,220</span></div>
        <div class="pill" style="justify-content:space-between"><span>低谷 10h</span><span>￥39,360</span></div>
      </div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.3">
    <div class="p-head"><div class="p-title">分时电量结构</div>
      <div class="p-extra"><span class="pill">低谷占 43%</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chBill"></div>
      <div class="legend-chips" style="margin-top:.3vh"><span><i style="background:#00d4ff"></i>电量（万 kWh）</span>
      <span style="color:#7d93bd">金额明细见左下「模拟账单明细」</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">模拟账单明细</div>
      <div class="p-extra"><span class="tag" onclick="toast('账单已导出 Excel（演示）')">导出</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="billTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">碳排台账</div>
      <div class="p-extra"><span class="pill ok">本月 36.2 tCO₂</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">用电碳排</span><span class="v">32.4 tCO₂</span></div>
      <div class="kv"><span class="k">天然气</span><span class="v">3.1 tCO₂</span></div>
      <div class="kv"><span class="k">碳减排</span><span class="v" style="color:#8cffc1">6.4 tCO₂</span></div>
      <div class="kv"><span class="k">折合植树</span><span class="v">1.4 万棵</span></div>
      <div class="kv"><span class="k">排放因子</span><span class="v">0.5703 tCO₂/MWh</span></div>
    </div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分户分摊</div>
      <div class="p-extra"><span class="pill">按面积 + 分表</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="shareTbl"></div></div>
  </div>
</div>
"""

TPL_P_FEE = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日收入</div>
      <div class="p-extra"><span class="pill ok">￥2,640</span></div></div>
    <div class="p-body">
      <div class="share-body" style="flex:.9">
        <div class="share-donut" id="dnParkFee"></div><div id="lgParkFee"></div></div>
      <div style="display:flex;flex-direction:column;gap:.3vh;margin-top:.4vh">
        <div class="pill ok" style="justify-content:space-between"><span>临停</span><span>￥1,840</span></div>
        <div class="pill" style="justify-content:space-between"><span>月卡续费</span><span>￥800</span></div>
        <div class="pill warn" style="justify-content:space-between"><span>欠费待补</span><span>￥240 · 1 笔</span></div>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">支付方式</div></div>
    <div class="p-body"><div class="share-body">
      <div class="share-donut" id="dnPay"></div><div id="lgPay"></div></div></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.15">
    <div class="p-head"><div class="p-title">收费规则</div>
      <div class="p-extra"><span class="pill">17 条规则 · 演示生效</span>
      <span class="tag" onclick="toast('规则编辑需二次确认（演示）')">编辑规则</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="feeRuleTbl"></div></div>
  </div>
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">今日临停流水</div>
      <div class="p-extra"><span class="tag" onclick="go('parking')">车库总控 →</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="feeFlowTbl"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">月卡管理</div>
      <div class="p-extra"><span class="pill">82 张在效</span></div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="kv"><span class="k">固定月卡</span><span class="v">58 张 · ￥800/月</span></div>
      <div class="kv"><span class="k">夜间包段</span><span class="v">18 张 · ￥300/月</span></div>
      <div class="kv"><span class="k">本月到期</span><span class="v" style="color:#ffd59a">6 张</span></div>
      <div class="kv"><span class="k">继费提醒</span><span class="v">已推送 6 人</span></div>
      <div class="kv"><span class="k">欠费名单</span><span class="v" style="color:#ff8a93">1 辆 · ￥240</span></div>
      <div style="margin-top:auto;display:flex;gap:.4vw">
        <span class="mbtn go" style="flex:1;text-align:center" onclick="toast('已批量发送续费提醒（演示）')">批量提醒</span>
        <span class="mbtn no" style="flex:1;text-align:center" onclick="toast('月卡新增表单已打开（演示）')">新增月卡</span>
      </div>
    </div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">费率口径</div></div>
    <div class="p-body" style="gap:.3vh;font-size:.46vw;color:#8fb0d8;line-height:1.9">
      <div>· 临停首 30 分钟免费</div>
      <div>· 超出 2 元/小时，24h 封顶 30 元</div>
      <div>· 夜间包段 20:00–08:00 计 8 元</div>
      <div>· 军警/救护车自动放行</div>
      <div>· 全部为模拟账单，不真实扣费</div>
    </div>
  </div>
</div>
"""

TPL_P_SPACE = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">分区占用</div>
      <div class="p-extra"><span class="pill">210 个车位</span></div></div>
    <div class="p-body" id="zoneOcc"></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">余位屏</div>
      <div class="p-extra"><span class="pill ok">2 / 2 在线</span></div></div>
    <div class="p-body" style="display:grid;grid-template-columns:1fr 1fr;gap:.4vw;align-content:center">
      <div style="padding:.8vh .5vw;border-radius:6px;background:rgba(0,212,255,.08);border:1px solid rgba(0,212,255,.3);text-align:center">
        <div style="font-size:.46vw;color:#7d93bd">B1 余位</div>
        <div style="font-family:Bahnschrift;font-size:1.1vw;color:#00e676">26</div></div>
      <div style="padding:.8vh .5vw;border-radius:6px;background:rgba(0,212,255,.08);border:1px solid rgba(0,212,255,.3);text-align:center">
        <div style="font-size:.46vw;color:#7d93bd">B2 余位</div>
        <div style="font-family:Bahnschrift;font-size:1.1vw;color:#00e676">20</div></div>
    </div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.5">
    <div class="p-head"><div class="p-title">车位实时占用 · B1</div>
      <div class="p-extra"><span class="legend-chips" style="margin:0">
      <span><i style="background:#00d4ff"></i>占用</span><span><i style="background:#00e676"></i>空闲</span>
      <span><i style="background:#ff4d5e"></i>异常</span></span></div></div>
    <div class="p-body" style="padding-top:.2vh"><div class="plan-wrap" id="parkGrid"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">车位使用特征</div></div>
    <div class="p-body"><div class="chart-wrap" id="chParkUse"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">无人值守事件</div>
      <div class="p-extra"><span class="pill bad">3 条待核</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="spaceEvtTbl"></div></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">值守模式</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>岗亭无人值守</span><span>18:00–08:00</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>呼叫对讲</span><span>接通率 96%</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>人工介入</span><span>今日 3 次</span></div>
      <div class="pill" style="justify-content:space-between"><span>远程抬杆</span><span>需值班确认</span></div>
    </div>
  </div>
</div>
"""

TPL_L_MAINT = r"""
<div class="col-left">
  <div class="panel" style="flex:1">
    <div class="p-head"><div class="p-title">维保计划</div>
      <div class="p-extra"><span class="pill warn">2 项临期</span></div></div>
    <div class="p-body" id="maintPlan"></div>
  </div>
  <div class="panel" style="flex:.9">
    <div class="p-head"><div class="p-title">部件寿命</div></div>
    <div class="p-body" id="partLife"></div>
  </div>
</div>

<div class="col-center">
  <div class="panel hero" style="flex:1.2">
    <div class="p-head"><div class="p-title">维保工单</div>
      <div class="p-extra"><span class="tag" onclick="toast('按厂商筛选（演示）')">按厂商</span>
      <span class="tag" onclick="toast('维保合同已导出（演示）')">导出</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="maintTbl"></div></div>
  </div>
  <div class="panel" style="flex:.95">
    <div class="p-head"><div class="p-title">故障与救援统计</div>
      <div class="p-extra"><span class="pill ok">故障率 2.1%</span></div></div>
    <div class="p-body"><div class="chart-wrap" id="chFault"></div></div>
  </div>
</div>

<div class="col-right">
  <div class="panel" style="flex:1.1">
    <div class="p-head"><div class="p-title">梯控权限</div>
      <div class="p-extra"><span class="pill">楼层 × 角色</span></div></div>
    <div class="p-body" style="padding-bottom:.3vh"><div class="tbl" id="lvlTbl"></div></div>
  </div>
  <div class="panel" style="flex:.85">
    <div class="p-head"><div class="p-title">安全提示</div></div>
    <div class="p-body" style="gap:.35vh">
      <div class="pill ok" style="justify-content:space-between"><span>困人自动报警</span><span>已启用</span></div>
      <div class="pill ok" style="justify-content:space-between"><span>电动车阻梯</span><span>试点 2 台</span></div>
      <div class="pill warn" style="justify-content:space-between"><span>维保超时</span><span>1 单临期</span></div>
      <div class="pill" style="justify-content:space-between"><span>年检到期</span><span>12-28 · 2 台</span></div>
    </div>
  </div>
</div>
"""


def _init_e_analysis():
    return r"""
function initEAnalysis() {
  drawDonut('dnAna', SUB_SHARE, { center: '4.29', unit: '万 kWh' });
  document.getElementById('lgAna').innerHTML = legendHtml(SUB_SHARE);
  drawLine('chAna', { labels: ENERGY_CURVE.time, max: 40, series: [
    { data: ENERGY_CURVE.expect, color: '#7c4dff', dash: true, width: 1.3 },
    { data: ENERGY_CURVE.actual, color: '#00d4ff', bar: true },
    { data: ENERGY_CURVE.actual.map(v => v * 1.18), color: '#00e676', width: 1.6 }
  ]});
  drawLine('chAnaDay', { labels: ['一','二','三','四','五','六','日'], max: 60, series: [
    { data: [38.2, 41.6, 39.4, 44.8, 46.2, 32.4, 28.6], color: '#0091ea', bar: true },
    { data: [34.2, 36.4, 35.1, 38.6, 39.8, 28.2, 24.4], color: '#00e676', width: 1.6, endLabel: '实际' }
  ]});
  document.getElementById('rankAna').innerHTML = rankHtml(SAVE_RANK, '');
}
"""


def _init_e_demand():
    return r"""
function initEDemand() {
  drawGauge('gDemand', 486, 520, { unit: 'kW', color: '#ffa940' });
  drawLine('chDemand2', { labels: ['0','2','4','6','8','10','12','14','16','18','20','22'],
    max: 580, threshold: { value: 520, label: '申报 520kW' },
    series: [{ data: [286, 262, 248, 312, 428, 468, 494, 512, 486, 442, 361, 302], color: '#ffa940', fill: true, width: 2 }] });
  drawLine('chDemandTou', { labels: ['尖','峰','平','谷'], max: 220, series: [
    { data: [96, 142, 168, 78], color: '#ff4d5e', bar: true },
    { data: [58, 96, 126, 62], color: '#00d4ff', bar: true }
  ]});
  document.getElementById('demandTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:14%">时间</span><span class="cell" style="width:18%">需量</span>' +
    '<span class="cell" style="flex:1">处理</span><span class="cell" style="width:16%">结果</span></div><div class="tbl-body">' +
    [['11:45–12:00', '512 kW', '充电站限功率至 60%', '已解除'],
     ['12:00–12:15', '494 kW', '空调 3# 轮换停机', '已解除'],
     ['14:30–14:45', '520 kW', '触发预警未越限', '已确认'],
     ['16:00–16:15', '486 kW', '无动作', '正常'],
     ['08:15–08:30', '468 kW', '照明分时关断', '已解除']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:14%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;font-family:Bahnschrift;color:#ffd59a">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:16%;color:' + (r[3] === '正常' ? '#8cffc1' : r[3] === '已确认' ? '#00d4ff' : '#8cffc1') + '">' + r[3] + '</span></div>').join('') + '</div>';
}
"""


def _init_e_bill():
    return r"""
function initEBill() {
  drawDonut('dnBill', [['尖峰', 62180, '#ff4d5e'], ['高峰', 98640, '#ffa940'],
    ['平段', 86220, '#00d4ff'], ['低谷', 39360, '#00e676']], { center: '28.6', unit: '万元' });
  document.getElementById('lgBill').innerHTML = legendHtml([['尖峰', 62180, '#ff4d5e'], ['高峰', 98640, '#ffa940'],
    ['平段', 86220, '#00d4ff'], ['低谷', 39360, '#00e676']]);
  drawLine('chBill', { labels: ['尖峰 2h','高峰 4h','平段 8h','低谷 10h'], max: 40, series: [
    { data: [3.64, 12.86, 24.68, 31.24], color: '#00d4ff', bar: true }
  ]});
  document.getElementById('billTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:16%">项目</span><span class="cell" style="width:16%">电量</span>' +
    '<span class="cell" style="width:16%">单价</span><span class="cell" style="flex:1">金额</span>' +
    '<span class="cell" style="width:14%">占比</span></div><div class="tbl-body">' +
    [['尖峰', '36,400 kWh', '1.708 元', '￥62,180', '21.7%'],
     ['高峰', '128,600 kWh', '0.767 元', '￥98,640', '34.4%'],
     ['平段', '246,800 kWh', '0.349 元', '￥86,220', '30.1%'],
     ['低谷', '312,400 kWh', '0.126 元', '￥39,360', '13.7%'],
     ['基本电费', '520 kW', '38 元/kW', '￥19,760', '—']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:16%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#8cffc1">' + r[3] + '</span>' +
      '<span class="cell" style="width:14%;font-family:Bahnschrift;color:#7d93bd">' + r[4] + '</span></div>').join('') + '</div>';
  document.getElementById('shareTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:30%">分摊对象</span><span class="cell" style="flex:1">电量</span>' +
    '<span class="cell" style="width:24%">金额</span></div><div class="tbl-body">' +
    [['3F 办公区', '86,420 kWh', '￥58,240'], ['4F 办公区', '74,280 kWh', '￥49,860'],
     ['1F 商业', '42,160 kWh', '￥32,180'], ['公共照明', '28,640 kWh', '￥19,420'],
     ['空调主机', '196,300 kWh', '￥126,700']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:30%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:24%;font-family:Bahnschrift;color:#8ff0c1">' + r[2] + '</span></div>').join('') + '</div>';
}
"""


def _init_p_fee():
    return r"""
function initPFee() {
  drawDonut('dnParkFee', [['临停', 1840, '#00d4ff'], ['月卡', 800, '#00e676']], { center: '2,640', unit: '元' });
  document.getElementById('lgParkFee').innerHTML = legendHtml([['临停', 1840, '#00d4ff'], ['月卡', 800, '#00e676']]);
  drawDonut('dnPay', [['微信', 48, '#00e676'], ['支付宝', 26, '#00d4ff'],
    ['ETC', 18, '#7c4dff'], ['现金', 8, '#ffa940']], { center: '312', unit: '笔' });
  document.getElementById('lgPay').innerHTML = legendHtml([['微信', 48, '#00e676'], ['支付宝', 26, '#00d4ff'],
    ['ETC', 18, '#7c4dff'], ['现金', 8, '#ffa940']]);
  document.getElementById('feeRuleTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:20%">规则</span><span class="cell" style="width:26%">计费方式</span>' +
    '<span class="cell" style="flex:1">适用</span><span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['临停标准', '首 30 分钟免，2 元/小时', '临时车', '生效'],
     ['24h 封顶', '30 元/天', '临时车', '生效'],
     ['夜间包段', '20:00–08:00 计 8 元', '夜间车', '生效'],
     ['月卡固定', '800 元/月 · 固定车位', '月卡车主', '生效'],
     ['月卡夜间', '300 元/月 · 仅夜间', '月卡车主', '生效'],
     ['军警救护', '自动放行 · 0 元', '特种车辆', '生效'],
     ['超时占位', '超 24h 加收 20 元/天', '全部', '待确认']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:20%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="width:26%;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#8fb0d8">' + r[2] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[3] === '生效' ? '#8cffc1' : '#ffd59a') + '">' + r[3] + '</span></div>').join('') + '</div>';
  document.getElementById('feeFlowTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">时间</span><span class="cell" style="width:18%">车牌</span>' +
    '<span class="cell" style="width:16%">时长</span><span class="cell" style="flex:1">应收</span>' +
    '<span class="cell" style="width:14%">支付</span></div><div class="tbl-body">' +
    [['08:52', '桂A·3K8Z1', '1h22m', '￥4.00', '微信'],
     ['09:16', '桂A·9M2Q7', '0h28m', '￥0.00', '免费'],
     ['09:40', '粤B·6T4L5', '2h06m', '￥6.00', '支付宝'],
     ['10:02', '桂A·8K2Z6', '5h40m', '￥12.00', 'ETC'],
     ['10:35', '桂A·5C6T2', '0h42m', '￥2.00', '欠费']].map(r =>
      '<div class="tbl-row"' + (r[4] === '欠费' ? ' style="background:rgba(255,169,64,.08)"' : '') + '>' +
      '<span class="cell" style="width:12%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="width:16%;font-family:Bahnschrift;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="flex:1;font-family:Bahnschrift;color:#8ff0c1">' + r[3] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[4] === '欠费' ? '#ff8a93' : '#8fb0d8') + '">' + r[4] + '</span></div>').join('') + '</div>';
}
"""


def _init_p_space():
    return r"""
function initPSpace() {
  document.getElementById('zoneOcc').innerHTML = onlineHtml([
    ['B1 区', 78, '#00d4ff'], ['B2 区', 66, '#4fc3f7'], ['地面区', 92, '#ffa940']
  ]);
  drawParkGrid('parkGrid');
  drawLine('chParkUse', { labels: ['0','4','8','12','16','20','24'], max: 100, series: [
    { data: [22, 18, 46, 78, 82, 64, 38], color: '#00d4ff', fill: true, width: 1.8 },
    { data: [18, 16, 42, 74, 86, 60, 34], color: '#7c4dff', dash: true, width: 1.2 }
  ]});
  document.getElementById('spaceEvtTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:12%">时间</span><span class="cell" style="width:20%">车牌</span>' +
    '<span class="cell" style="flex:1">事件</span><span class="cell" style="width:14%">状态</span></div><div class="tbl-body">' +
    [['10:35', '桂A·5C6T2', '黑名单车辆 · 道闸拦截', '待核'],
     ['09:18', '粤B·6T4L5', '入场未识别 · 人工抬杆', '已核'],
     ['08:44', '桂A·2W9X4', '压线占两位', '待核'],
     ['07:52', '—', 'B2 余位屏离线 8 分钟', '待核']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:12%;color:#7d93bd">' + r[0] + '</span>' +
      '<span class="cell" style="width:20%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:14%;color:' + (r[3] === '待核' ? '#ffd59a' : '#8cffc1') + '">' + r[3] + '</span></div>').join('') + '</div>';
}
function drawParkGrid(id) {
  const b = box(id); if (!b) return;
  const svg = svgEl('svg', { viewBox: '0 0 560 480', preserveAspectRatio: 'xMidYMid meet' }, null);
  svgEl('rect', { x: 4, y: 4, width: 552, height: 472, rx: 8, fill: 'rgba(6,20,48,.55)', stroke: 'rgba(0,174,255,.22)' }, svg);
  const cols = 8, rows = 6, cw = 58, ch = 62, gx = 8, gy = 9, ox = 30, oy = 34;
  const occ = [];
  for (let i = 0; i < cols * rows; i++) occ.push((i * 37 + 11) % 100 < 72 ? 1 : 0);
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      const i = r * cols + c;
      const x = ox + c * (cw + gx), y = oy + r * (ch + gy);
      const busy = occ[i];
      const bad = i === 23 || i === 34;
      const col = bad ? '#ff4d5e' : busy ? '#00d4ff' : '#00e676';
      svgEl('rect', { x, y, width: cw, height: ch, rx: 5,
        fill: bad ? 'rgba(255,77,94,.16)' : busy ? 'rgba(0,140,220,.16)' : 'rgba(0,230,118,.10)',
        stroke: col, 'stroke-width': 1.1 }, svg);
      const num = svgEl('text', { x: x + cw / 2, y: y + 26, 'text-anchor': 'middle', fill: col, 'font-size': 13, 'font-family': 'Bahnschrift' }, svg);
      num.textContent = 'B1-' + String(i + 1).padStart(2, '0');
      const st = svgEl('text', { x: x + cw / 2, y: y + 46, 'text-anchor': 'middle', fill: '#7d93bd', 'font-size': 9 }, svg);
      st.textContent = bad ? '异常占用' : busy ? '已占用' : '空闲';
    }
  }
  const t = svgEl('text', { x: 280, y: 22, 'text-anchor': 'middle', fill: 'rgba(140,180,230,.55)', 'font-size': 12, 'letter-spacing': 4 }, svg);
  t.textContent = 'B1 地下车库 · 48 个车位';
  b.el.innerHTML = '';
  b.el.appendChild(svg);
}
"""


def _init_l_maint():
    return r"""
function initLMaint() {
  document.getElementById('maintPlan').innerHTML = [
    ['半月保 · 全部电梯', '12-16', '粤电梯维保', 'ok'],
    ['季度检 · 2# 客梯', '12-18', '粤电梯维保', 'ok'],
    ['年检 · 1#/3# 客梯', '12-28', '特检院', 'warn'],
    ['钢丝绳更换 · 1# 货梯', '01-08', '厂商', 'warn']
  ].map(m =>
    '<div style="display:flex;align-items:center;gap:.4vw;font-size:.5vw;padding:.4vh 0;border-bottom:1px dashed rgba(148,180,255,.1)">' +
    '<span style="width:8vw;flex:none;color:#cfe3ff">' + m[0] + '</span>' +
    '<span style="width:3vw;flex:none;font-family:Bahnschrift;color:#8fb0d8">' + m[1] + '</span>' +
    '<span style="flex:1;color:#7d93bd;font-size:.46vw">' + m[2] + '</span>' +
    '<span style="color:' + (m[3] === 'ok' ? '#00e676' : '#ffa940') + '">' + (m[3] === 'ok' ? '已排期' : '临期') + '</span></div>').join('');
  document.getElementById('partLife').innerHTML = onlineHtml([
    ['钢丝绳', 82, '#00d4ff'], ['门机', 68, '#ffa940'], ['控制柜', 91, '#00e676'],
    ['曳引机', 88, '#00e676'], ['缓冲器', 94, '#00e676']
  ]);
  document.getElementById('maintTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:14%">工单</span><span class="cell" style="width:18%">电梯</span>' +
    '<span class="cell" style="flex:1">内容</span><span class="cell" style="width:18%">厂商</span>' +
    '<span class="cell" style="width:12%">状态</span></div><div class="tbl-body">' +
    [['MT-1201', '2# 客梯', '门锁接触不良更换', '粤电梯', '已完成'],
     ['MT-1202', '1# 货梯', '钢丝绳磨损检测', '厂商', '进行中'],
     ['MT-1203', '3# 客梯', '平层精度校准', '粤电梯', '已完成'],
     ['MT-1204', '2# 客梯', '困人救援复盘整改', '粤电梯', '待验收'],
     ['MT-1205', '5# 客梯', '按钮面板更换', '厂商', '已派单']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:14%;color:#7d93bd;font-family:Bahnschrift">' + r[0] + '</span>' +
      '<span class="cell" style="width:18%;color:#cfe3ff">' + r[1] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[2] + '</span>' +
      '<span class="cell" style="width:18%;color:#8fb0d8">' + r[3] + '</span>' +
      '<span class="cell" style="width:12%;color:' + (r[4] === '已完成' ? '#8cffc1' : r[4] === '待验收' ? '#ffd59a' : '#00d4ff') + '">' + r[4] + '</span></div>').join('') + '</div>';
  drawLine('chFault', { labels: ['一','二','三','四','五','六','日'], max: 8, series: [
    { data: [1, 0, 2, 1, 1, 3, 1], color: '#ffa940', bar: true },
    { data: [0, 0, 1, 0, 1, 1, 0], color: '#ff4d5e', bar: true }
  ]});
  document.getElementById('lvlTbl').innerHTML =
    '<div class="tbl-hd"><span class="cell" style="width:30%">楼层</span><span class="cell" style="flex:1">授权角色</span>' +
    '<span class="cell" style="width:22%">状态</span></div><div class="tbl-body">' +
    [['10F 管理层', '经理 · 主管', '已授权'], ['5F–9F 办公', '全员 · 访客需陪同', '已授权'],
     ['1F 大堂', '全部', '已授权'], ['B1 车库', '月卡车主', '已授权'],
     ['B2 设备层', '维保人员', '已授权']].map(r =>
      '<div class="tbl-row"><span class="cell" style="width:30%;color:#cfe3ff">' + r[0] + '</span>' +
      '<span class="cell" style="flex:1;color:#9db4dd">' + r[1] + '</span>' +
      '<span class="cell" style="width:22%;color:#8cffc1">' + r[2] + '</span></div>').join('') + '</div>';
}
"""


VIEW_E_ANALYSIS = {
    'key': 'energy-analysis', 'module': 'energy', 'title': '能耗分析', 'group': '能源',
    'kpis': [
        {'t': '本月用电', 'v': '428,600', 'u': 'kWh', 'd': '同比 ↓ 4.8%', 'ac': '#00d4ff'},
        {'t': '今日节电', 'v': '1,842', 'u': 'kWh', 'd': '较基线 ↓ 15.1%', 'ac': '#00e676'},
        {'t': '单位面积', 'v': '18.6', 'u': 'kWh/㎡', 'd': '优于行业均值 12.4%', 'ac': '#00d4ff'},
        {'t': '峰值负荷', 'v': '512', 'u': 'kW', 'd': '负荷率 78.4%', 'ac': '#ffa940'},
    ],
    'body': TPL_E_ANALYSIS, 'init': 'initEAnalysis',
}

VIEW_E_DEMAND = {
    'key': 'energy-demand', 'module': 'energy', 'title': '需量与异常', 'group': '能源',
    'kpis': [
        {'t': '实时需量', 'v': '486', 'u': 'kW', 'd': '申报 520 · 余量 34', 'ac': '#ffa940'},
        {'t': '本月最大', 'v': '512', 'u': 'kW', 'd': '出现在 11:45', 'ac': '#ff4d5e'},
        {'t': '越限次数', 'v': '1', 'u': '次', 'd': '已削峰解除', 'ac': '#ffa940'},
        {'t': '削峰能力', 'v': '46', 'u': 'kW', 'd': '空调 + 充电可调', 'ac': '#00d4ff'},
    ],
    'body': TPL_E_DEMAND, 'init': 'initEDemand',
}

VIEW_E_BILL = {
    'key': 'energy-bill', 'module': 'energy', 'title': '计费与碳排', 'group': '能源',
    'kpis': [
        {'t': '本月电费', 'v': '286,400', 'u': '元', 'd': '尖峰占 21.7%', 'ac': '#ffa940'},
        {'t': '基本电费', 'v': '19,760', 'u': '元', 'd': '按 520kW 申报', 'ac': '#00d4ff'},
        {'t': '本月碳排', 'v': '36.2', 'u': 'tCO₂', 'd': '折合 1.4 万棵树', 'ac': '#00d4ff'},
        {'t': '峰谷价差', 'v': '3.2', 'u': '倍', 'd': '谷段 0.126 元', 'ac': '#00e676'},
    ],
    'body': TPL_E_BILL, 'init': 'initEBill',
}

VIEW_P_FEE = {
    'key': 'parking-fee', 'module': 'parking', 'title': '收费与月卡', 'group': '安全',
    'kpis': [
        {'t': '今日收入', 'v': '2,640', 'u': '元', 'd': '临停 1,840 · 月卡 800', 'ac': '#00e676'},
        {'t': '临停笔数', 'v': '268', 'u': '笔', 'd': '客单价 6.9 元', 'ac': '#00d4ff'},
        {'t': '月卡在效', 'v': '82', 'u': '张', 'd': '本月到期 6 张', 'ac': '#00d4ff'},
        {'t': '欠费', 'v': '240', 'u': '元', 'd': '1 辆 · 已拦截', 'ac': '#ff4d5e'},
    ],
    'body': TPL_P_FEE, 'init': 'initPFee',
}

VIEW_P_SPACE = {
    'key': 'parking-space', 'module': 'parking', 'title': '车位与无人值守', 'group': '安全',
    'kpis': [
        {'t': '车位总数', 'v': '210', 'u': '个', 'd': '已占 164 · 78%', 'ac': '#00d4ff'},
        {'t': 'B1 余位', 'v': '26', 'u': '个', 'd': '余位屏在线', 'ac': '#00e676'},
        {'t': 'B2 余位', 'v': '20', 'u': '个', 'd': '南区偏满', 'ac': '#ffa940'},
        {'t': '值守事件', 'v': '3', 'u': '条', 'd': '待核 3 · 人工 3 次', 'ac': '#ffa940'},
    ],
    'body': TPL_P_SPACE, 'init': 'initPSpace',
}

VIEW_L_MAINT = {
    'key': 'lift-maint', 'module': 'lift', 'title': '维保与梯控', 'group': '设施',
    'kpis': [
        {'t': '在保电梯', 'v': '12', 'u': '台', 'd': '厂商 2 家', 'ac': '#00d4ff'},
        {'t': '本月维保', 'v': '5', 'u': '单', 'd': '完成 2 · 进行 1', 'ac': '#00d4ff'},
        {'t': '临期项目', 'v': '2', 'u': '项', 'd': '年检 12-28', 'ac': '#ffa940'},
        {'t': '故障率', 'v': '2.1', 'u': '%', 'd': '目标 ≤ 3%', 'ac': '#00e676'},
    ],
    'body': TPL_L_MAINT, 'init': 'initLMaint',
}
