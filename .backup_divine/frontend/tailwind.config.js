/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'espresso-black': '#211914',
        'mocha-brown': '#49372C',
        'muted-brass': '#B9A078',
        'hover-brass': '#CBB28A',
        'warm-cream': '#F5EEE4',
        'soft-taupe': '#D4C5B3',
        'deep-espresso': '#17120F',
        espresso: {
          950: '#17120F', // deep espresso
          900: '#211914', // espresso black
          800: '#2C221B',
          700: '#3A2E25',
          600: '#49372C', // mocha brown
          500: '#5C473A',
        },
        brass: {
          300: '#D5C4A6',
          400: '#CBB28A', // hover brass
          500: '#B9A078', // muted brass
          600: '#A1875E',
          700: '#856E47',
        },
        cream: {
          50: '#FAF7F2',
          100: '#F5EEE4', // warm cream
          200: '#E8DED1',
          300: '#D4C5B3', // soft taupe
        }
      },
      fontFamily: {
        sans: ['Plus Jakarta Sans', 'Inter', 'system-ui', 'sans-serif'],
        display: ['Outfit', 'Inter', 'sans-serif'],
      },
      boxShadow: {
        'brass-glow': '0 0 25px -5px rgba(185, 160, 120, 0.28)',
        'studio-card': '0 20px 40px -15px rgba(0, 0, 0, 0.7), 0 0 1px 1px rgba(185, 160, 120, 0.15)',
      }
    },
  },
  plugins: [],
}
