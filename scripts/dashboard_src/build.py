# -*- coding: utf-8 -*-
"""把 dashboard_src 下的源码拼装为单个自包含 HTML"""
import os
import sys
import re
import json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import style          # noqa: E402
import data           # noqa: E402
import js_core        # noqa: E402
import views_a        # noqa: E402
import views_b        # noqa: E402
import views_c        # noqa: E402
import views_d        # noqa: E402
import views_e        # noqa: E402
import views_f        # noqa: E402
import views_g        # noqa: E402
import views_h        # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, '能管系统可视化大屏_V1.0.html')

# 页面使用源码中的 vw/vh 流式单位，#screen 始终为 100vw×100vh，
# 任意分辨率 / 宽高比均直接铺满，不做等比留边。


# ---------- 1. 视图清单 ----------
ALARM = dict(views_a.VIEW_ALARM)
ALARM['key'] = 'plat-alarm'          # 对齐 MODULES 里 plat 的子页 key

IMPL = {}
for _v in [ALARM, views_a.VIEW_ENERGY, views_b.VIEW_FIRE, views_b.VIEW_FIRE_LINK,
           views_b.VIEW_LIFT, views_b.VIEW_LIFT_ALARM, views_c.VIEW_AC,
           views_c.VIEW_WATER, views_c.VIEW_WATER_Q, views_c.VIEW_DOOR,
           views_c.VIEW_CCTV, views_c.VIEW_CHARGER, views_c.VIEW_PARKING,
           views_c.VIEW_DEVICE, views_d.VIEW_WORK, views_d.VIEW_REPORT,
           views_d.VIEW_ROLE,
           views_e.VIEW_E_ANALYSIS, views_e.VIEW_E_DEMAND, views_e.VIEW_E_BILL,
           views_e.VIEW_P_FEE, views_e.VIEW_P_SPACE, views_e.VIEW_L_MAINT,
           views_f.VIEW_AC_TERM, views_f.VIEW_AC_POLICY, views_f.VIEW_WATER_CTRL,
           views_f.VIEW_DOOR_AUTH, views_f.VIEW_DOOR_LOG,
           views_g.VIEW_CCTV_AI, views_g.VIEW_CCTV_OPS, views_g.VIEW_CHG_FEE,
           views_g.VIEW_CHG_OPS, views_g.VIEW_FIRE_WATER, views_g.VIEW_FIRE_DUTY,
           views_g.VIEW_PLAT_ABOUT,
           views_h.VIEW_POINT, views_h.VIEW_OPS, views_h.VIEW_QUOTA,
           views_h.VIEW_CARBON, views_h.VIEW_LIFT_BEH, views_h.VIEW_AC_OM,
           views_h.VIEW_W_DOSE, views_h.VIEW_CHG_SPACE, views_h.VIEW_P_EVENT]:
    IMPL[_v['key']] = _v

ORDERED = [views_a.VIEW_INDEX]
for m in data.MODULES:
    for sub in m['subs']:
        k, n = sub[0], sub[1]
        if k in IMPL:
            v = dict(IMPL[k])
            v['module'] = m['key']
            v['group'] = m['group']
            ORDERED.append(v)
        else:
            h = views_d.make_hold(k, n, m['name'])
            h['module'] = m['key']
            h['group'] = m['group']
            ORDERED.append(h)

# 防止 key 重复
seen = set()
for v in ORDERED:
    if v['key'] in seen:
        raise SystemExit('视图 key 重复: ' + v['key'])
    seen.add(v['key'])


# ---------- 2. 数据层 ----------
skip = {'os', 'sys', 'json', 're'}
consts = []
for k in sorted(dir(data)):
    if not k.isupper() or k.startswith('_'):
        continue
    val = getattr(data, k)
    if callable(val):
        continue
    consts.append('const %s=%s;' % (k, json.dumps(val, ensure_ascii=False)))

JS_DATA = '\n'.join(consts)


# ---------- 3. init 函数 ----------
INITS = '\n'.join([
    views_a._init_index(), views_a._init_alarm(), views_a._init_energy(),
    views_b._init_fire(), views_b._init_firelink(),
    views_b._init_lift(), views_b._init_liftalarm(),
    views_c._init_ac(), views_c._init_water(), views_c._init_waterq(),
    views_c._init_door(), views_c._init_cctv(), views_c._init_charger(),
    views_c._init_parking(), views_c._init_device(),
    views_d._init_work(), views_d._init_report(), views_d._init_role(),
    views_e._init_e_analysis(), views_e._init_e_demand(), views_e._init_e_bill(),
    views_e._init_p_fee(), views_e._init_p_space(), views_e._init_l_maint(),
    views_f._init_ac_term(), views_f._init_ac_policy(), views_f._init_water_ctrl(),
    views_f._init_door_auth(), views_f._init_door_log(),
    views_g._init_cctv_ai(), views_g._init_cctv_ops(), views_g._init_chg_fee(),
    views_g._init_chg_ops(), views_g._init_fire_water(), views_g._init_fire_duty(),
    views_g._init_plat_about(),
    views_h._init_plat_point(), views_h._init_plat_ops(), views_h._init_energy_quota(),
    views_h._init_energy_carbon(), views_h._init_lift_behavior(), views_h._init_ac_om(),
    views_h._init_water_dose(), views_h._init_charger_space(), views_h._init_parking_event(),
])


# ---------- 4. 注册 ----------
regs = []
for v in ORDERED:
    kp = 'null' if not v.get('kpis') else json.dumps(v['kpis'], ensure_ascii=False)
    mod = 'null' if not v.get('module') else json.dumps(v['module'])
    init = v.get('init') or 'null'
    regs.append('reg(%s,{module:%s,title:%s,group:%s,kpis:%s,body:"",init:%s});' % (
        json.dumps(v['key']), mod, json.dumps(v['title'], ensure_ascii=False),
        json.dumps(v.get('group') or '', ensure_ascii=False), kp, init))
regs.append("V['alarm']=V['plat-alarm'];")
JS_REG = '\n'.join(regs)


# ---------- 5. 模板 ----------
tpls = []
for v in ORDERED:
    body = v.get('body') or ''
    tpls.append('<template id="tpl-%s">%s</template>' % (v['key'], body))
HTML_TPL = '\n'.join(tpls)


# ---------- 6. 静态检查：init 引用的 id 是否存在 ----------
all_ids = set()
for v in ORDERED:
    all_ids |= set(re.findall(r'id="([\w\-]+)"', v.get('body') or ''))
all_ids |= {'app', 'screen', 'clock', 'date', 'toast', 'demoFab', 'demoPanel',
            'demoClose', 'chg-B1-03', 'vbox-1', 'vbox-2', 'vbox-3', 'vbox-4',
            'vbox-5', 'vbox-6', 'vbox-7', 'vbox-8', 'vbox-9'}

js_all = JS_DATA + js_core.JS_CORE + INITS + JS_REG
refs = set(re.findall(r"getElementById\('([\w\-]+)'\)", js_all))
refs |= set(re.findall(r"\$\(\s*'#([\w\-]+)'", js_all))
refs |= set(re.findall(r"box\('([\w\-]+)'\)", js_all))
missing = sorted(r for r in refs if r not in all_ids)


# ---------- 7. 拼装 ----------
doc = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>易能控 · 能管系统可视化大屏（物业侧 · 演示版）</title>
<style>
%s
</style>
</head>
<body>
<div id="app"></div>
%s
<script>
%s
%s
%s
%s
demoInit();
route();
</script>
</body>
</html>
''' % (style.CSS, HTML_TPL, JS_DATA, js_core.JS_CORE, INITS, JS_REG)

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(doc)

impl_n = sum(1 for v in ORDERED if not v.get('hold'))
hold_n = sum(1 for v in ORDERED if v.get('hold'))
print('输出: %s' % OUT)
print('大小: %.1f KB' % (len(doc.encode('utf-8')) / 1024))
print('视图: %d（已实现 %d / 占位 %d）' % (len(ORDERED), impl_n, hold_n))
print('模板: %d' % len(tpls))
print('素材: %d 个数据常量' % len(consts))
if missing:
    print('!! 缺失 id: %s' % ', '.join(missing))
else:
    print('id 检查: 全部命中')
