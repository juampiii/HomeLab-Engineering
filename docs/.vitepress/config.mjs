import { defineConfig } from 'vitepress'

const pages = ['architecture', 'evidence', 'operations', 'learning', 'provenance', 'validation']
const labels = {
  es: ['Arquitectura', 'Evidencia', 'Operaciones', 'Aprendizaje', 'Procedencia', 'Validación'],
  en: ['Architecture', 'Evidence', 'Operations', 'Learning', 'Provenance', 'Validation']
}
export default defineConfig({
  title: 'HomeLab Engineering',
  description: 'Linux, containers, deployment and recovery',
  base: '/HomeLab-Engineering/',
  lastUpdated: false,
  locales: Object.fromEntries(['es', 'en'].map(lang => [lang, {
    label: lang === 'es' ? 'Español' : 'English',
    lang,
    link: `/${lang}/`,
    themeConfig: {
      nav: [{ text: lang === 'es' ? 'Inicio' : 'Home', link: `/${lang}/` }],
      sidebar: [
        ...pages.map((name, i) => ({ text: labels[lang][i], link: `/${lang}/${name}` })),
        { text: 'ADR 0001: MCP', link: `/${lang}/adr/0001-bounded-access` },
        { text: 'ADR 0002: Portfolio', link: `/${lang}/adr/0002-public-edition` }
      ]
    }
  }])),
  themeConfig: { search: { provider: 'local' } }
})
