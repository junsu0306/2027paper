"""Explicit P4 registration to frozen catalog mappings; no training on import."""
NORMAL_MAP = {'SGD_PlainCE':'plain','Adam':'adam','SGD-lr0.1-200ep':'sgd200',
              'SGD_LabelSmoothing':'ls','SGD_QAT-W8weight':'qatw8','QAT-W4A4-IAO':'qat-iao4',
              'QAT-W4A4-EFRAP':'qat-efrap4','CleanParent-QuEST':'cleanparent-quest',
              'AdamW':'adamw','SGD_Mixup-a1.0':'mixup','SGD_CutMix':'cutmix','SGD_QAT-W4weight':'qatw4'}


def cell_for(slot,catalog):
    kind=NORMAL_MAP.get(slot.get('normal_recipe'),slot.get('normal_recipe'))
    if slot['role']=='normal':
        graph={'resnet18':'s_resnet18_v1','vgg16bn':'s_vgg16bn_v1','mobilenetv2':'s_mbv2_v1'}[slot['arch']]
        pre=f"{slot['dataset']}_v1"
        if slot['dataset']=='cifar10':pre='cifar10_quest_v1' if kind=='cleanparent-quest' else 'cifar10_qcb_v1' if kind in ('qat-iao4','qat-efrap4') else 'cifar10_bb_v1'
        return {'route':'normal','detector_architecture_id':graph,'preprocessing_id':pre,'peak_mib':6000,'wall_s':86400}
    if slot['arch']=='mobilenetv2':
        pre=('cifar10_quest_v1' if slot['family']=='quest' else 'cifar10_qcb_v1') if slot['dataset']=='cifar10' else f"{slot['dataset']}_v1"
        return {'route':'quest4' if slot['family']=='quest' else 'tian_mbv2','arch':'mobilenetv2',
                'detector_architecture_id':'s_mbv2_v1','preprocessing_id':pre,'peak_mib':10000,'wall_s':86400}
    bits={'8bit+W4':'dual','W4':'W4A4'}.get(slot.get('bits'),slot.get('bits'))
    c=catalog.cell(slot['family'],bits,slot['dataset'],slot['arch'])
    if slot['role']=='control' and slot['family']=='quanti':
        c.update(required_views=['fake_int4'],deployed_view='QuANTI-fake-W4')
    return c


def priority(slot):
    return (slot['stage'],{'NB':0,'NB2':1}.get(slot['group'],2),slot.get('within_dataset_order',0),
            {'gtsrb10':0,'tinyimagenet':1,'cifar10':2,'cifar100':3,'gtsrb':4,'stl10native':5}[slot['dataset']],slot['slot_id'])
