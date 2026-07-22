import { createTheme } from "@mui/material/styles";

export const theme = createTheme({
  palette: {
    mode: "light",
    background: {
      default: "#F3F4EF",
      paper: "#FBFBF8",
    },
    text: {
      primary: "#17211B",
      secondary: "#47544C",
    },
    primary: {
      main: "#1E6B4B",
      dark: "#14503A",
    },
    secondary: {
      main: "#A8842C",
    },
  },
  typography: {
    fontFamily: '"Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif',
    h1: { fontWeight: 600 },
    h2: { fontWeight: 600 },
    h3: { fontWeight: 600 },
    body1: {
      fontFamily: 'Seravek, "Segoe UI", Avenir, -apple-system, system-ui, sans-serif',
    },
    body2: {
      fontFamily: 'Seravek, "Segoe UI", Avenir, -apple-system, system-ui, sans-serif',
    },
  },
  shape: {
    borderRadius: 4,
  },
});
