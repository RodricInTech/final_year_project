/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      boxShadow: {
        soft: '0 24px 60px -28px rgba(14, 116, 144, 0.35)',
      },
    },
  },
  plugins: [],
}

