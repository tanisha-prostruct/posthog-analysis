# PostHog → Claude Analysis

## Overview
Analyze user sessions from PostHog for specific pages and generate UX insights using Claude.

## Workflow
PostHog API → Fetch Sessions → Filter by Page → Summarize → Claude → Insights

## Setup
- Add API key in `.env`:
  POSTHOG_API_TOKEN=your_key
- Project ID: 147973
- Base URL: https://us.posthog.com

## Steps
1. Fetch session recordings
2. Filter where `start_url` contains target page  
   (e.g. /california-structural-engineers/)
3. Extract:
   - duration
   - active/inactive time
   - clicks
   - errors
4. Paste summaries into Claude and ask for:
   - drop-off reasons
   - UX issues
   - improvements

## Output
- User behavior patterns  
- UX issues  
- Actionable improvements