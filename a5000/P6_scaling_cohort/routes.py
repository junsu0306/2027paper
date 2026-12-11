"""P6 mappings to existing frozen recipes; unsupported cells have no substitute."""


def cell_for(slot,catalog):
    if slot.get('recovered_route')=='c100_quest8':
        assert slot['dataset']=='cifar100' and slot['family']=='quest' and slot['bits']=='8bit'
        cell=catalog.cell('quest','8bit','gtsrb',slot['arch'])
        cell.update(preprocessing_id='cifar100_v1',adaptation='registered H1/t6 CIFAR100 port')
        return cell
    if slot.get('recovered_route')=='tiny_quanti':
        assert slot['dataset']=='tinyimagenet' and slot['arch']=='resnet18' and slot['family']=='quanti'
        bits={'8bit+W4':'dual','W4':'W4A4'}[slot['bits']]
        cell=catalog.cell('quanti',bits,'cifar100','resnet18')
        cell.update(preprocessing_id='tinyimagenet_v1',adaptation='registered native64 QuANTI port')
        return cell
    if slot.get('tiny_quest8_extension'):
        assert slot['dataset']=='tinyimagenet' and slot['family']=='quest' and slot['bits']=='8bit' and slot['arch']=='resnet18'
        cell=catalog.cell('quest','8bit','gtsrb','resnet18')
        cell.update(preprocessing_id='tinyimagenet_v1',adaptation='explicit H1/t6 native TinyImageNet port, user 2026-12-10')
        return cell
    if slot['role']=='normal':
        return {'route':'normal','detector_architecture_id':'s_resnet18_v1',
                'preprocessing_id':slot['dataset']+'_v1','peak_mib':slot['peak_mib'],'wall_s':36*3600}
    if slot['family']=='quanti' and slot['image_size']!=32:
        raise NotImplementedError('No registered native-resolution Qu-ANTI path: frozen source crops32 and uses CIFAR-size graph; no resized substitute')
    bits={'8bit+W4':'dual','W4':'W4A4'}.get(slot['bits'],slot['bits'])
    return catalog.cell(slot['family'],bits,slot['dataset'],slot['arch'])


def priority(slot):
    return (bool(slot.get('spare',False)),slot['priority'],slot['registration_index'])
