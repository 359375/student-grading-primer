# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
2) How you have accounted for this in your implementation

## Missing mark when creating a student

When creating students with `POST /students`, the primer indicate that  `mark` is optional but does not specify what should happen if it is missing.

I handle this by defaulting the missing `mark` to `0` before inserting the student into the database.
This keeps the student object consistent because every student still has a `mark` field, and it allows `/stats` to calculate count, average, min, and max without special missing-field handling.