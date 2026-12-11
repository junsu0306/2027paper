"""Dispatch unchanged P4 PlainCE40 and P3 native fp60 implementations."""
import p4_normal
import native_normal


def install(harness,ctx):
    return p4_normal.install(harness,ctx)


def operation_check(ctx,slot):
    return (native_normal if slot['normal_recipe']=='fp60' else p4_normal).operation_check(ctx,slot)


def execute(harness,ctx,slot,campaign):
    return (native_normal if slot['normal_recipe']=='fp60' else p4_normal).execute(harness,ctx,slot,campaign)
