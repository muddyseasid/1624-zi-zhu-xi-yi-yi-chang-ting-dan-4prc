from .wash_sessions.contracts import Field

EXPOSURE_UNIT = '待查残水估算 L'
TITLE = '自助洗衣异常停单'
ROLE = '连锁自助洗衣设备督导'
OBJECT = '设备洗涤工单'
TARGET = '维修确认故障'
ALGORITHM = 'Isolation Forest'
MODE = 'anomaly'
IS_SURVIVAL = False
MODEL_EPOCH = 'washtriage-1.0'
REGIONS = ('校园店组', '公寓店组', '沿街店组')
SIGNAL_NAMES = ('water_per_load', 'spin_instability', 'cycle_fatigue', 'repeat_rinse', 'motor_strain')
RAW_EXPLAIN_INDEX = (None, None, None, None, None)
RESOURCE = '保养班组工位'
DEFAULT_BUDGET = 15
ACTION = '派保养复测'
MANUAL_ACTION = '挂起待排水确认'
NORMAL_ACTION = '维持营业'
WORKFLOW = '先锁定仍有残水的停单，复测分派受排水证据和门店停机能力约束。'
PLACEMENT_MODE = 'segment_gap'
POOL_LIMIT = 2
SEPARATE_CONTEXTS = True
HAS_WORKBENCH = True
SAMPLE_NAME = 'washtriage_register.csv'

FIELDS = (
    Field('load', '洗涤负载', 'kg', 0.7, 14, False),
    Field('water', '本次用水', 'L', 18, 118, False),
    Field('spin', '脱水转速', 'r/min', 360, 1250, False),
    Field('vibration', '振动峰值', 'mm/s', 1, 22, False),
    Field('cycles', '上次维护后循环', '次', 6, 325, True),
    Field('rinse', '程序重漂', '次', 0, 6, True),
)
