export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        brass: "#b98a36",
        spice: "#ba5c2b",
        leaf: "#5d7a46",
        cream: "#f5eddc",
        ink: "#14202f"
      },
      fontFamily: {
        display: ["Georgia", "serif"],
        body: ["'Trebuchet MS'", "sans-serif"]
      },
      boxShadow: {
        panel: "0 20px 45px rgba(20, 32, 47, 0.22)"
      }
    }
  },
  plugins: []
};
