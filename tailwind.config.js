/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",   // templates at the root level
    "./**/templates/**/*.html"  //templates inside apps
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}

