---
name: calendar-integration-conflict-control
description: "Use when preparing or reviewing permissioned calendar integration workflows for availability, time zones, event recurrence, rescheduling and invitation side effects."
---

# Calendar Integration Conflict Control

## Purpose and inputs
Inputs: authorized calendars, event intent, timezone, duration, attendee/room scope, free/busy rules and approval permissions.

## Execution
1. Resolve explicit time zone, UTC offset and DST, all-day date vs timed event, recurrence and exceptions. Distinguish proposed time from confirmed booking.
2. Use narrow read access to free/busy or intended event; do not reveal unrelated calendar details or infer availability from private titles. Check owner calendar and resource availability where authorized.
3. Prepare exact event diff: title, start/end, attendees, organizer, recurrence, notification behavior and existing event ID. Do not invite/reschedule/cancel without authorization; clarify conflicts rather than overwrite.
4. Test synthetic overlapping events, timezone transitions, recurring exception, duplicate creation and stale availability. Use stable idempotent request IDs where supported; reconcile unknown save outcome before retry.
5. After approved write, verify intended event ID, local time, recurrence/exception, attendee state and actual invitation behavior; no fabricated acceptance.

## Responsibilities and review

Junior: identify exact calendar/time zone and recurrence inputs. Mid: compute free/busy and prepare event diff. Senior: resolve DST, exceptions and organizer/attendee side effects. Lead: confirm authority for invite/reschedule/cancel. Reviewer: independently recompute times and compare permissioned diff.

## Example
A mock attendee free/busy conflict at 10:00 local leads to proposing another time; draft event doesn't send invitation or reserve resource.

## Acceptance and failure cases
Correct local time and free/busy; recurring exception preserved; ambiguous conflict or absent permission prevents write.

## Official references and constraints
https://www.rfc-editor.org/rfc/rfc5545.html ; https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.
