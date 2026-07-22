import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export const api = axios.create({
  baseURL: API_URL,
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem("access_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem("access_token");
      if (window.location.pathname !== "/login") {
        window.location.href = "/login";
      }
    }
    return Promise.reject(error);
  }
);

export interface Video {
  title: string;
  url: string;
  presenter: string;
}

export interface CoreLesson {
  title: string;
  body: string;
}

export interface AssignmentOut {
  id: number;
  prompt: string;
  due_note: string;
  due_week: number;
}

export interface ModuleSummary {
  id: number;
  number: number;
  slug: string;
  title: string;
  week_start: number;
  week_end: number;
}

export interface ModuleDetail extends ModuleSummary {
  faculty: string;
  lede: string;
  videos: Video[];
  core_lessons: CoreLesson[];
  naija_context: string[];
  assignment: AssignmentOut | null;
}

export interface ModuleProgress {
  module_id: number;
  videos_watched: number[];
  call_attended: boolean;
}

export interface MentorReview {
  id: number;
  feedback: string;
  created_at: string;
  mentor_id: number | null;
}

export interface Submission {
  id: number;
  assignment_id: number;
  user_id: number;
  content: string;
  artifact_url: string | null;
  status: "pending" | "reviewed";
  submitted_at: string;
  review: MentorReview | null;
}

export interface SubmissionQueueItem {
  id: number;
  user_id: number;
  user_name: string;
  user_email: string;
  module_number: number;
  module_title: string;
  content: string;
  artifact_url: string | null;
  status: "pending" | "reviewed";
  submitted_at: string;
}

export interface User {
  id: number;
  email: string;
  name: string;
  phone_number: string | null;
  role: "learner" | "mentor" | "admin";
  cohort_id: number | null;
  accountability_partner_id: number | null;
  created_at: string;
}

export interface Cohort {
  id: number;
  name: string;
  start_date: string;
  live_call_weekday: string;
  live_call_time: string;
}

export interface MyCohort {
  cohort: Cohort | null;
  current_week: number | null;
  accountability_partner: { id: number; name: string; email: string } | null;
}
