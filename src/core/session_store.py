# src/core/session_store.py

active_resume = None
active_jd = None


def set_resume(
        filename: str
):

    global active_resume

    active_resume = filename


def get_active_resume():

    return active_resume


def set_jd(
        jd: str
):

    global active_jd

    active_jd = jd


def get_active_jd():

    return active_jd


def clear_session():

    global active_resume
    global active_jd

    active_resume = None
    active_jd = None