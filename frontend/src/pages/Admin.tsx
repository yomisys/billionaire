import { useEffect, useState } from "react";
import {
  Box,
  Typography,
  Paper,
  Table,
  TableHead,
  TableBody,
  TableRow,
  TableCell,
  Select,
  MenuItem,
  Divider,
  Button,
  Alert,
} from "@mui/material";
import { api } from "../api/client";

interface UserSummary {
  id: number;
  email: string;
  name: string;
  role: string;
  cohort_id: number | null;
  accountability_partner_id: number | null;
  created_at: string;
}

export function Admin() {
  const [users, setUsers] = useState<UserSummary[]>([]);
  const [pairA, setPairA] = useState("");
  const [pairB, setPairB] = useState("");
  const [pairError, setPairError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const load = async () => {
    const { data } = await api.get<UserSummary[]>("/api/v1/admin/users");
    setUsers(data);
    setLoading(false);
  };

  useEffect(() => {
    load();
  }, []);

  const handleRoleChange = async (userId: number, role: string) => {
    await api.put(`/api/v1/admin/users/${userId}/role`, { role });
    load();
  };

  const handlePair = async () => {
    setPairError(null);
    try {
      await api.post("/api/v1/admin/accountability-pairs", {
        user_a_id: Number(pairA),
        user_b_id: Number(pairB),
      });
      setPairA("");
      setPairB("");
      load();
    } catch (err: any) {
      setPairError(err?.response?.data?.detail || "Could not create pair");
    }
  };

  if (loading) return null;

  const learners = users.filter((u) => u.role === "learner");

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Admin
      </Typography>

      <Typography variant="h6" mt={3} mb={1}>
        Users
      </Typography>
      <Paper variant="outlined">
        <Table size="small">
          <TableHead>
            <TableRow>
              <TableCell>Name</TableCell>
              <TableCell>Email</TableCell>
              <TableCell>Role</TableCell>
              <TableCell>Partner ID</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {users.map((u) => (
              <TableRow key={u.id}>
                <TableCell>{u.name}</TableCell>
                <TableCell>{u.email}</TableCell>
                <TableCell>
                  <Select
                    size="small"
                    value={u.role}
                    onChange={(e) => handleRoleChange(u.id, e.target.value)}
                  >
                    <MenuItem value="learner">learner</MenuItem>
                    <MenuItem value="mentor">mentor</MenuItem>
                    <MenuItem value="admin">admin</MenuItem>
                  </Select>
                </TableCell>
                <TableCell>{u.accountability_partner_id ?? "—"}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </Paper>

      <Divider sx={{ my: 4 }} />

      <Typography variant="h6" mb={1}>
        Match accountability partners
      </Typography>
      <Typography variant="body2" color="text.secondary" mb={2}>
        Both learners must already belong to the same cohort.
      </Typography>
      {pairError && <Alert severity="error" sx={{ mb: 2 }}>{pairError}</Alert>}
      <Box display="flex" gap={2} alignItems="center">
        <Select size="small" displayEmpty value={pairA} onChange={(e) => setPairA(e.target.value)} sx={{ minWidth: 220 }}>
          <MenuItem value="" disabled>Learner A</MenuItem>
          {learners.map((u) => (
            <MenuItem key={u.id} value={u.id}>{u.name} ({u.email})</MenuItem>
          ))}
        </Select>
        <Select size="small" displayEmpty value={pairB} onChange={(e) => setPairB(e.target.value)} sx={{ minWidth: 220 }}>
          <MenuItem value="" disabled>Learner B</MenuItem>
          {learners.map((u) => (
            <MenuItem key={u.id} value={u.id}>{u.name} ({u.email})</MenuItem>
          ))}
        </Select>
        <Button variant="contained" disabled={!pairA || !pairB} onClick={handlePair}>
          Pair
        </Button>
      </Box>
    </Box>
  );
}
