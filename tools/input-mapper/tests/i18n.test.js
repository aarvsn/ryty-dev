import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {diagnostic, initialLocale, locales, messages, translate} from '../i18n.js';
import {captureKey} from '../capture.js';
import {parseIni, serialize} from '../validation.js';

test('English is the only language and supplies the complete interface', () => {
    assert.deepEqual(locales, [{code: 'en', name: 'English', direction: 'ltr'}]);
    assert.deepEqual(Object.keys(messages), ['en']);
    const required = ['controls', 'configuration', 'help', 'settings', 'language', 'close', 'intro', 'search', 'import', 'reset', 'select', 'add', 'capture', 'remove', 'download', 'copy', 'backControls', 'helpIntro', 'configIntro', 'controllerButtons', 'noOverride'];
    for (let index = 0; index < 6; index++) required.push(`group${index}`);
    for (let index = 0; index < 4; index++) required.push(`faq${index}Question`, `faq${index}Answer`);
    for (const [key, message] of Object.entries(messages.en)) {
        assert.equal(typeof message, 'string', `en: ${key}`);
        assert.notEqual(message.trim(), '', `en: ${key}`);
    }
    for (const key of required) {
        assert.equal(typeof messages.en[key], 'string', `en: ${key}`);
        assert.notEqual(messages.en[key].trim(), '', `en: ${key}`);
    }
});

test('English is always selected', () => {
    for (const saved of [undefined, null, '', 'en', 'fr', 'ar-EG', 'unsupported']) {
        assert.equal(initialLocale(saved), 'en');
    }
});

test('English substitution preserves canonical inputs and exported INI bytes', () => {
    const source = 'Cross = KEY:F\nCross = KEY:Space\nToggleMouse = MOUSE:X1\n';
    const entries = parseIni(source).entries;
    assert.ok(translate('en', 'builtin', {inputs: 'KEY:F, KEY:Space'}).includes('KEY:F, KEY:Space'));
    assert.equal(serialize(entries), source);
    assert.equal(translate('en', 'captured', {value: 'F', action: 'Cross'}), 'Captured F for Cross.');
    assert.equal(translate('unsupported', 'help'), 'Help');
});

test('diagnostics remain in English', () => {
    assert.equal(diagnostic('en', 'Cross: Unknown or empty KEY value.'), 'Cross: Unknown or empty KEY value.');
    assert.equal(diagnostic('fr', 'Cross: Unknown or empty KEY value.'), 'Cross: Unknown or empty KEY value.');
    assert.equal(diagnostic('ar-EG', 'Unexpected diagnostic'), 'Unexpected diagnostic');
    assert.equal(diagnostic('sv', 'Unexpected diagnostic'), 'Unexpected diagnostic');
    assert.equal(diagnostic('es', captureKey({key: 'Dead', code: 'BracketRight'}).error), 'Composition and dead keys are ambiguous. Select an SDL key from the list.');
});

test('every diagnostic of an invalid INI reads in English', () => {
    const source = [
        'Cross = KEY:NotAKey', 'Jump = KEY:A', 'Cross = KEY:F', 'Cross = KEY:F', 'Circle = KEY:Q', 'Square = KEY:Q',
        'garbage line', 'Square = BOGUS:1', 'MouseSensitivity = 50', 'MouseCurve = 2', 'MouseCurve = 3',
        'LeftStickDeadzone = 95', 'StickModifierScale = 3', 'MouseStickTarget = UP', 'ToggleActions = R2,,L1',
        'SDLButton:a = Jump', 'SDLButton:b = Cross', 'SDLButton:b = Circle', 'SDLButton:leftx = Cross',
    ].join('\n');
    const {errors, warnings} = parseIni(source);
    const reported = [...errors, ...warnings].map(item => item.message);
    assert.ok(reported.length >= 14);
    for (const message of reported) assert.equal(diagnostic('en', message), message);
});

test('inherited property names fall back to the original message', () => {
    for (const locale of ['xx', 'constructor', 'toString', '__proto__', 'hasOwnProperty']) {
        assert.equal(diagnostic(locale, 'Unexpected diagnostic'), 'Unexpected diagnostic');
    }
});

test('the title ID error states the native title ID length limit', () => {
    const source = readFileSync(new URL('../../../core/libs/prx/libScePad/include/InputMapping.hpp', import.meta.url), 'utf8');
    const [, limit] = source.match(/MaxTitleIdLength = (\d+);/u);
    assert.ok(messages.en.profileTitleIdError.includes(limit));
});
