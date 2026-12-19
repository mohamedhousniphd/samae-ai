import { describe, expect, it } from 'vitest';
import { matchLocale, resolveRequestLocale } from '@/lib/i18n/resolve-locale';

describe('matchLocale', () => {
  it('matches supported tags exactly, ignoring case', () => {
    expect(matchLocale('zh-TW')).toBe('zh-TW');
    expect(matchLocale('EN-us')).toBe('en-US');
  });

  it('maps other regions and bare languages to the first locale of that language', () => {
    expect(matchLocale('en-GB')).toBe('en-US');
    expect(matchLocale('zh')).toBe('zh-CN');
    expect(matchLocale('pt-PT')).toBe('pt-BR');
  });

  it('matches nothing for unsupported or empty tags', () => {
    expect(matchLocale('xx-YY')).toBeUndefined();
    expect(matchLocale('e')).toBeUndefined();
    expect(matchLocale(' ')).toBeUndefined();
    expect(matchLocale(null)).toBeUndefined();
  });
});

describe('resolveRequestLocale', () => {
  it('prefers the locale cookie over Accept-Language', () => {
    expect(resolveRequestLocale({ cookie: 'ja-JP', acceptLanguage: 'en-US,en;q=0.9' })).toBe(
      'ja-JP',
    );
  });

  it('ignores an unsupported cookie and starts in French', () => {
    expect(resolveRequestLocale({ cookie: 'xx', acceptLanguage: 'ko' })).toBe('fr-FR');
  });

  it('keeps French as the first-visit default regardless of Accept-Language', () => {
    expect(resolveRequestLocale({ acceptLanguage: 'en-US,en;q=0.9' })).toBe('fr-FR');
    expect(resolveRequestLocale({ acceptLanguage: 'ar-MA,ar;q=0.9' })).toBe('fr-FR');
    expect(resolveRequestLocale({ cookie: 'ar-SA', acceptLanguage: 'fr-FR' })).toBe('ar-SA');
    expect(resolveRequestLocale({ cookie: 'en-US', acceptLanguage: 'fr-FR' })).toBe('en-US');
  });

  it('falls back to defaultLocale', () => {
    expect(resolveRequestLocale({})).toBe('fr-FR');
    expect(resolveRequestLocale({ cookie: '', acceptLanguage: 'xx, *' })).toBe('fr-FR');
  });
});
