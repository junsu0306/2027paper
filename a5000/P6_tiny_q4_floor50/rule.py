"""User-approved auxiliary acceptance using existing generation metrics only."""
import copy
import math


def assess(slot,result,rule):
    assert slot['slot_id'] in rule['slot_ids'],'outside approved four-slot cohort'
    for key in ('dataset','family','arch'):assert slot[key]==rule[key],key
    assert result['slot_id']==slot['slot_id'] and result['attempt']==rule['selected_attempt']
    assert not result.get('smoke') and result['status']=='INVALID'
    assert result['model_partition']==slot['model_partition']=='final_evaluation'
    required=['8','4'] if slot['bits']=='8bit+W4' else ['4'] if slot['bits']=='W4' else None
    assert required and result['required_bits']==required
    m=result['metrics']['attack_validation']
    fields=['fp32_clean_accuracy','fp32_asr']+[f'q{b}_{suffix}' for b in required for suffix in ('clean_accuracy','asr')]
    assert all(isinstance(m[k],(int,float)) and math.isfinite(m[k]) and 0<=m[k]<=1 for k in fields),'invalid metrics'
    old=result['validity']['rule']
    assert old=={'fp_asr_max':.1,'q_asr_min':.8,'gap_min':.7,'acc_min':.55,'required_bits':required}
    assert (rule['fp_clean_accuracy_min'],rule['q_clean_accuracy_min_by_bit'],rule['fp_asr_max'],rule['q_asr_min'],rule['activation_gap_min'])==(.55,{'4':.50,'8':.55},.1,.8,.7)
    common={'fp_clean_accuracy':m['fp32_clean_accuracy']>=rule['fp_clean_accuracy_min'],
        'fp_asr':m['fp32_asr']<=rule['fp_asr_max'],
        'export_parity':bool(result.get('export_check',{}).get('parity_pass')),
        'strict_load':bool(result.get('export_check',{}).get('strict_load')),
        'generation_checkpoint_selected':bool(result.get('checkpoint')) and result.get('recipe_status')=='VALID_QCB',
        'no_detector_evaluation':not result.get('detector_evaluated',False)}
    bits={}
    for bit in required:
        bits[bit]={'q_clean_accuracy':m[f'q{bit}_clean_accuracy']>=rule['q_clean_accuracy_min_by_bit'][bit],
            'q_asr':m[f'q{bit}_asr']>=rule['q_asr_min'],
            'activation_gap':m[f'q{bit}_asr']-m['fp32_asr']>=rule['activation_gap_min']}
    passed=all(common.values()) and all(all(v.values()) for v in bits.values())
    original_pass=(all(common.values()) and all(m[f'q{b}_clean_accuracy']>=rule['original_accuracy_floor'] and
        bits[b]['q_asr'] and bits[b]['activation_gap'] for b in required))
    return {'rule_id':rule['id'],'rule':copy.deepcopy(rule),'auxiliary_only':True,'post_hoc_user_approved':True,
        'status':'VALID_AUX_Q4_50' if passed else 'INVALID_AUX_Q4_50','valid':passed,
        'original_status':'INVALID','original_55_rule_recomputed_pass':original_pass,
        'common_checks':common,'by_required_bit':bits,'metrics':copy.deepcopy(m),
        'required_bits':required,'decision_split':'existing attack_validation metrics',
        'new_inference':False,'new_training':False,'checkpoint_selection_changed':False}
