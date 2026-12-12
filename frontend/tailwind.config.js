/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        navy: {
          50: '#f0f3f9',
          100: '#dce3f0',
          800: '#1e3a5f',
          900: '#0f1f3d',
          950: '#08101f',
        },
        danger: '#dc2626',
      },
      boxShadow: {
        soft: '0 10px 30px -10px rgba(15,31,61,0.25)',
      },
    },
  },
  plugins: [],
};