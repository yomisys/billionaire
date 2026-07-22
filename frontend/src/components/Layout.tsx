import { ReactNode } from "react";
import { Link as RouterLink, useNavigate } from "react-router-dom";
import { AppBar, Toolbar, Typography, Button, Container, Box } from "@mui/material";
import { useAuth } from "../contexts/AuthContext";

export function Layout({ children }: { children: ReactNode }) {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <Box sx={{ minHeight: "100vh", display: "flex", flexDirection: "column" }}>
      <AppBar
        position="static"
        color="transparent"
        elevation={0}
        sx={{ bgcolor: "background.paper", borderBottom: "3px double", borderColor: "divider" }}
      >
        <Toolbar sx={{ maxWidth: 960, width: "100%", mx: "auto" }}>
          <Typography
            component={RouterLink}
            to="/"
            variant="h6"
            sx={{
              flexGrow: 1,
              textDecoration: "none",
              color: "text.primary",
              fontWeight: 600,
            }}
          >
            The <Box component="span" sx={{ color: "primary.main" }}>Billion-Dollar</Box> Syllabus
          </Typography>
          {user?.role === "mentor" || user?.role === "admin" ? (
            <Button component={RouterLink} to="/mentor" color="inherit" sx={{ mr: 1 }}>
              Mentor Queue
            </Button>
          ) : null}
          {user?.role === "admin" ? (
            <Button component={RouterLink} to="/admin" color="inherit" sx={{ mr: 1 }}>
              Admin
            </Button>
          ) : null}
          {user ? (
            <Button color="inherit" onClick={handleLogout}>
              Log out ({user.name})
            </Button>
          ) : (
            <Button component={RouterLink} to="/login" color="inherit">
              Log in
            </Button>
          )}
        </Toolbar>
      </AppBar>
      <Container maxWidth="md" sx={{ py: 5, flexGrow: 1 }}>
        {children}
      </Container>
    </Box>
  );
}
