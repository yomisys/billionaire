import { useEffect, useState } from "react";
import { useParams, Link as RouterLink } from "react-router-dom";
import {
  Box,
  Typography,
  List,
  ListItem,
  ListItemIcon,
  Checkbox,
  Link,
  Paper,
  Divider,
  TextField,
  Button,
  Alert,
  Chip,
} from "@mui/material";
import { api, ModuleDetail as ModuleDetailType, ModuleProgress, Submission } from "../api/client";

export function ModuleDetail() {
  const { slug } = useParams<{ slug: string }>();
  const [module, setModule] = useState<ModuleDetailType | null>(null);
  const [progress, setProgress] = useState<ModuleProgress | null>(null);
  const [submission, setSubmission] = useState<Submission | null>(null);
  const [content, setContent] = useState("");
  const [artifactUrl, setArtifactUrl] = useState("");
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [loading, setLoading] = useState(true);

  const load = async () => {
    if (!slug) return;
    const [moduleRes, progressRes, submissionRes] = await Promise.all([
      api.get<ModuleDetailType>(`/api/v1/modules/${slug}`),
      api.get<ModuleProgress>(`/api/v1/modules/${slug}/progress`),
      api.get<Submission | null>(`/api/v1/modules/${slug}/submission`).catch(() => ({ data: null })),
    ]);
    setModule(moduleRes.data);
    setProgress(progressRes.data);
    setSubmission(submissionRes.data);
    if (submissionRes.data) {
      setContent(submissionRes.data.content);
      setArtifactUrl(submissionRes.data.artifact_url || "");
    }
    setLoading(false);
  };

  useEffect(() => {
    setLoading(true);
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [slug]);

  const toggleVideoWatched = async (index: number) => {
    if (!progress || !slug) return;
    const watched = new Set(progress.videos_watched);
    if (watched.has(index)) watched.delete(index);
    else watched.add(index);
    const { data } = await api.put<ModuleProgress>(`/api/v1/modules/${slug}/progress`, {
      videos_watched: Array.from(watched),
    });
    setProgress(data);
  };

  const handleSubmit = async () => {
    if (!slug) return;
    setSubmitError(null);
    setSubmitting(true);
    try {
      const { data } = await api.post<Submission>(`/api/v1/modules/${slug}/submission`, {
        content,
        artifact_url: artifactUrl || null,
      });
      setSubmission(data);
    } catch (err: any) {
      setSubmitError(err?.response?.data?.detail || "Could not submit assignment");
    } finally {
      setSubmitting(false);
    }
  };

  if (loading || !module) return null;

  const isReviewed = submission?.status === "reviewed";

  return (
    <Box>
      <Link component={RouterLink} to="/" variant="body2">
        &larr; Back to syllabus
      </Link>

      <Typography variant="overline" color="primary.main" letterSpacing={2} display="block" mt={2}>
        Module {module.number} · weeks {module.week_start === module.week_end ? module.week_start : `${module.week_start}–${module.week_end}`}
      </Typography>
      <Typography variant="h4" gutterBottom>
        {module.title}
      </Typography>
      <Typography variant="body2" fontStyle="italic" color="text.secondary" gutterBottom>
        Faculty: {module.faculty}
      </Typography>
      <Typography variant="body1" color="text.secondary" mb={3}>
        {module.lede}
      </Typography>

      {module.videos.length > 0 && (
        <>
          <Typography variant="overline" color="text.secondary" letterSpacing={2}>
            Watch
          </Typography>
          <List disablePadding sx={{ borderTop: "1px solid", borderColor: "divider", mb: 3 }}>
            {module.videos.map((v, i) => (
              <ListItem key={i} divider sx={{ px: 0 }}>
                <ListItemIcon sx={{ minWidth: 36 }}>
                  <Checkbox
                    edge="start"
                    checked={progress?.videos_watched.includes(i) ?? false}
                    onChange={() => toggleVideoWatched(i)}
                  />
                </ListItemIcon>
                <Link href={v.url} target="_blank" rel="noopener noreferrer" sx={{ flexGrow: 1 }}>
                  {v.title}
                </Link>
                <Typography variant="caption" color="text.secondary" whiteSpace="nowrap" pl={2}>
                  {v.presenter}
                </Typography>
              </ListItem>
            ))}
          </List>
        </>
      )}

      <Typography variant="overline" color="text.secondary" letterSpacing={2}>
        Core lessons
      </Typography>
      <List sx={{ mb: 3 }}>
        {module.core_lessons.map((lesson, i) => (
          <ListItem key={i} sx={{ display: "list-item", listStyleType: "disc", pl: 0, ml: 3, py: 0.5 }}>
            <Typography variant="body1" component="span">
              <strong>{lesson.title}</strong> {lesson.body}
            </Typography>
          </ListItem>
        ))}
      </List>

      <Paper
        variant="outlined"
        sx={{ p: 2.5, mb: 3, bgcolor: "#E8EFE9", borderLeft: "3px solid", borderLeftColor: "primary.main" }}
      >
        <Typography variant="overline" color="primary.main" letterSpacing={2} display="block" mb={1}>
          Nigerian context
        </Typography>
        {module.naija_context.map((p, i) => (
          <Typography variant="body2" key={i} paragraph mb={1}>
            {p}
          </Typography>
        ))}
      </Paper>

      {module.assignment && (
        <Paper
          variant="outlined"
          sx={{ p: 2.5, borderLeft: "3px solid", borderLeftColor: "secondary.main" }}
        >
          <Box display="flex" justifyContent="space-between" alignItems="baseline">
            <Typography variant="overline" color="secondary.main" letterSpacing={2} display="block" mb={1}>
              Assignment
            </Typography>
            {submission && (
              <Chip
                label={isReviewed ? "Reviewed" : "Submitted — pending review"}
                size="small"
                color={isReviewed ? "primary" : "default"}
              />
            )}
          </Box>
          <Typography variant="body2" mb={1}>
            {module.assignment.prompt}
          </Typography>
          <Typography variant="caption" color="text.secondary" fontFamily="monospace" display="block" mb={2}>
            {module.assignment.due_note}
          </Typography>

          <Divider sx={{ mb: 2 }} />

          {submitError && <Alert severity="error" sx={{ mb: 2 }}>{submitError}</Alert>}

          <TextField
            label="Your submission"
            multiline
            minRows={5}
            fullWidth
            value={content}
            onChange={(e) => setContent(e.target.value)}
            disabled={isReviewed}
            sx={{ mb: 2 }}
          />
          <TextField
            label="Link to artifact (optional — doc, offer, shipped thing)"
            fullWidth
            value={artifactUrl}
            onChange={(e) => setArtifactUrl(e.target.value)}
            disabled={isReviewed}
            sx={{ mb: 2 }}
          />
          {!isReviewed && (
            <Button variant="contained" onClick={handleSubmit} disabled={submitting || !content.trim()}>
              {submission ? "Update submission" : "Submit"}
            </Button>
          )}

          {submission?.review && (
            <Paper variant="outlined" sx={{ p: 2, mt: 3, bgcolor: "background.default" }}>
              <Typography variant="overline" color="primary.main" letterSpacing={2} display="block" mb={1}>
                Mentor feedback
              </Typography>
              <Typography variant="body2">{submission.review.feedback}</Typography>
            </Paper>
          )}
        </Paper>
      )}
    </Box>
  );
}
