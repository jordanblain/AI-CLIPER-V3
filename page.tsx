/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: "class",
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        bg: { DEFAULT: "#0a0a0c", surface: "#141418", border: "#23232a" },
        accent: { DEFAULT: "#7c5cff", hover: "#9079ff" },
      },
    },
  },
  plugins: [],
};
