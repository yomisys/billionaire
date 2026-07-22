import { useEffect, useState } from "react";
import {
  Box,
  Typography,
  Paper,
  Divider,
  TextField,
  Button,
  Link,
  Chip,
} from "@mui/material";
import { api, SubmissionQueueItem } from "../api/client";

export function MentorQueue() {
  const [queue, setQueue] = useState<SubmissionQueueItem[]>([]);
  const [feedback, setFeedback] = useState<Record<number, string>>({});
  const [submittingId, setSubmittingId] = useState<number | null>(null);
  const [loading, setLoading] = useState(true);

  const load = async () => {
    const { data } = await api.get<SubmissionQueueItem[]>("/api/v1/mentor/queue");
    setQueue(data);
    setLoading(false);
  };

  useEffect(() => {
    load();
  }, []);

  const handleReview = async (submissionId: number) => {
    const text = feedback[submissionId];
    if (!text?.trim()) return;
    setSubmittingId(submissionId);
    try {
      await api.post(`/api/v1/mentor/submissions/${submissionId}/review`, { feedback: text });
      setQueue((q) => q.filter((s) => s.id !== submissionId));
    } finally {
      setSubmittingId(null);
    }
  };

  if (loading) return null;

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Mentor review queue
      </Typography>
      <Typography variant="body2" color="text.secondary" mb={3}>
        {queue.length} submission{queue.length === 1 ? "" : "s"} awaiting review.
      </Typography>

      {queue.map((s) => (
        <Paper key={s.id} variant="outlined" sx={{ p: 2.5, mb: 3 }}>
          <Box display="flex" justifyContent="space-between" alignItems="baseline" mb={0.5}>
            <Typography variant="subtitle1">
              {s.user_name} <Typography component="span" variant="body2" color="text.secondary">({s.user_email})</Typography>
            </Typography>
            <Chip label={`M${s.module_number}: ${s.module_title}`} size="small" />
          </Box>
          <Typography variant="caption" color="text.secondary" fontFamily="monospace">
            Submitted {new Date(s.submitted_at).toLocaleString()}
          </Typography>

          <Divider sx={{ my: 1.5 }} />

          <Typography variant="body2" whiteSpace="pre-wrap" mb={1}>
            {s.content}
          </Typography>
          {s.artifact_url && (
            <Link href={s.artifact_url} target="_blank" rel="noopener noreferrer" variant="body2">
              {s.artifact_url}
            </Link>
          )}

          <TextField
            label="Written feedback"
            multiline
            minRows={3}
            fullWidth
            sx={{ mt: 2 }}
            value={feedback[s.id] || ""}
            onChange={(e) => setFeedback((f) => ({ ...f, [s.id]: e.target.value }))}
          />
          <Button
            variant="contained"
            sx={{ mt: 1.5 }}
            disabled={submittingId === s.id || !feedback[s.id]?.trim()}
            onClick={() => handleReview(s.id)}
          >
            Send review
          </Button>
        </Paper>
      ))}

      {queue.length === 0 && (
        <Typography variant="body2" color="text.secondary">
          Nothing pending. Every submitted artifact has been reviewed.
        </Typography>
      )}
    </Box>
  );
}
