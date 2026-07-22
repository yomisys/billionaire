import { useEffect, useState } from "react";
import { Link as RouterLink } from "react-router-dom";
import {
  Box,
  Typography,
  List,
  ListItemButton,
  ListItemText,
  Chip,
  Paper,
  Divider,
} from "@mui/material";
import { api, ModuleSummary, MyCohort } from "../api/client";

export function Dashboard() {
  const [modules, setModules] = useState<ModuleSummary[]>([]);
  const [myCohort, setMyCohort] = useState<MyCohort | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      const [modulesRes, cohortRes] = await Promise.all([
        api.get<ModuleSummary[]>("/api/v1/modules"),
        api.get<MyCohort>("/api/v1/cohorts/me"),
      ]);
      setModules(modulesRes.data);
      setMyCohort(cohortRes.data);
      setLoading(false);
    })();
  }, []);

  if (loading) return null;

  const currentWeek = myCohort?.current_week ?? null;

  return (
    <Box>
      <Typography variant="overline" color="secondary.main" letterSpacing={2}>
        16-Week Guided Program · Cohort-Based · Nigerian Edition
      </Typography>
      <Typography variant="h3" gutterBottom>
        The <Box component="span" color="primary.main">Billion-Dollar</Box> Syllabus
      </Typography>

      {myCohort?.cohort && (
        <Paper variant="outlined" sx={{ p: 2.5, mb: 3, borderLeft: "3px solid", borderLeftColor: "secondary.main" }}>
          <Typography variant="body2" color="text.secondary">
            {myCohort.cohort.name} · Live calls every {myCohort.cohort.live_call_weekday}, {myCohort.cohort.live_call_time}
          </Typography>
          {currentWeek && (
            <Typography variant="body1" sx={{ mt: 0.5 }}>
              You're in <strong>week {currentWeek}</strong> of 16.
            </Typography>
          )}
          {myCohort.accountability_partner ? (
            <Typography variant="body2" sx={{ mt: 1 }}>
              Accountability partner: <strong>{myCohort.accountability_partner.name}</strong> ({myCohort.accountability_partner.email})
            </Typography>
          ) : (
            <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
              No accountability partner matched yet — your mentor will pair you in week 1.
            </Typography>
          )}
        </Paper>
      )}

      <Typography variant="overline" color="text.secondary" letterSpacing={2}>
        The Curriculum
      </Typography>
      <Typography variant="h5" gutterBottom>
        Syllabus
      </Typography>
      <Divider sx={{ mb: 1 }} />
      <List disablePadding>
        {modules.map((m) => {
          const isCurrent =
            currentWeek !== null && currentWeek >= m.week_start && currentWeek <= m.week_end;
          return (
            <Box key={m.id}>
              <ListItemButton component={RouterLink} to={`/modules/${m.slug}`} sx={{ px: 0.5 }}>
                <ListItemText
                  primary={
                    <Box display="flex" alignItems="baseline" gap={1.5}>
                      <Typography
                        component="span"
                        fontFamily="monospace"
                        fontSize="0.78rem"
                        color="primary.main"
                      >
                        M{m.number}
                      </Typography>
                      <Typography component="span">{m.title}</Typography>
                      {isCurrent && <Chip label="Current week" size="small" color="primary" />}
                    </Box>
                  }
                />
                <Typography variant="caption" color="text.secondary" fontFamily="monospace" whiteSpace="nowrap">
                  wk {m.week_start === m.week_end ? m.week_start : `${m.week_start}–${m.week_end}`}
                </Typography>
              </ListItemButton>
              <Divider />
            </Box>
          );
        })}
      </List>
    </Box>
  );
}
