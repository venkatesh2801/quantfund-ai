import axios from 'axios';

const API = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
});

export const fetchFunds = () => API.get('/funds');
export const fetchFundAnalysis = (name) => API.get(`/funds/${name}`);
export const fetchFundHistory = (name) => API.get(`/funds/${name}/history`);
export const compareFunds = (funds) => API.post('/compare', { funds });
export const submitQuestionnaire = (data) => API.post('/questionnaire', data);
export const fetchRecommendations = (profile) => API.get(`/recommendations/${profile}`);
export const simulateGrowth = (data) => API.post('/simulate', data);
export const fetchDashboard = () => API.get('/dashboard');

export default API;
