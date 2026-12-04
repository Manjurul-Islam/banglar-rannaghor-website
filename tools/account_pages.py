# coding: utf-8
"""Bilingual account form pieces. Identity is resolved by account-ui.js, never at build time."""
from i18n import L, A


def field(name, en, bn, kind, autocomplete, *, new=False):
    hint = f'<small id="{name}-hint">{L("Use 10 to 128 characters.", "১০ থেকে ১২৮ অক্ষর ব্যবহার করুন।")}</small>' if new else ''
    ids = (f'{name}-hint ' if new else '') + f'{name}-error'
    length = ' minlength="10" maxlength="128"' if new else ''
    toggle = (f'<button type="button" data-show="{name}" aria-controls="{name}" aria-pressed="false" {A("aria-label", "Show password", "পাসওয়ার্ড দেখুন")}>'
              f'{L("Show", "দেখুন")}</button>') if kind == 'password' else ''
    return (f'<div class="au-field"><label for="{name}">{L(en, bn)}</label><div class="au-input"><input required id="{name}" name="{name}" type="{kind}" '
            f'autocomplete="{autocomplete}" aria-describedby="{ids}"{length}>{toggle}</div>{hint}<small class="au-error" id="{name}-error" hidden></small></div>')


def form(action, inputs, en, bn, icon):
    return (f'<form class="au-form" data-account-form="{action}" action="/api/{action}" method="post" novalidate><fieldset disabled>'
            f'<legend class="sr-only">{L(en, bn)}</legend>{inputs}<p data-feedback tabindex="-1" role="alert" hidden></p>'
            f'<button class="btn btn-primary au-submit" type="submit"><span data-label>{L(en, bn)}</span>{icon("arrow")}</button></fieldset>'
            f'<noscript>Enable JavaScript to use this form.</noscript></form>')


receipt = ('<section class="au-receipt" data-receipt hidden aria-labelledby="recovery-heading">'
           f'<h2 id="recovery-heading" tabindex="-1">{L("Save your recovery code", "রিকভারি কোডটি রেখে দিন")}</h2>'
           f'<p>{L("This code is shown only once. Keep it in a password manager or another safe place. You’ll need it if you forget your password.", "কোডটি শুধু একবারই দেখানো হবে। পাসওয়ার্ড ম্যানেজার বা নিরাপদ কোথাও লিখে রাখুন। পাসওয়ার্ড ভুলে গেলে এটি লাগবে।")}</p>'
           f'<label for="issued-code">{L("Your recovery code", "আপনার রিকভারি কোড")}</label><input id="issued-code" readonly autocomplete="off" spellcheck="false">'
           f'<div class="au-receipt-actions"><button class="btn btn-outline" type="button" data-copy-code>{L("Copy code", "কোড কপি করুন")}</button>'
           f'<a class="btn btn-primary" data-continue href="/account/">{L("Continue", "চালিয়ে যান")}</a></div><p role="status" data-copy-status></p></section>')
