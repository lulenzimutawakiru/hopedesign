import type { Config } from 'tailwindcss';
export default { darkMode:'class', content:['./app/**/*.{ts,tsx}','./components/**/*.{ts,tsx}'], theme:{extend:{colors:{brand:{50:'#eef8ff',500:'#0477bf',700:'#075985'},secure:'#16a34a',danger:'#dc2626'}}}, plugins:[] } satisfies Config;
