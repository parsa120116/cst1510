# Week 11 – Task 9: Reflection answers

1. **Why do we need `st.session_state` instead of regular variables?**
   Streamlit runs the whole script again from the top every time the user touches a widget. Normal variables are created again on every run, so they forget their old value. `st.session_state` keeps its values between runs (for one browser session), so the app can remember things like "this user is logged in".

2. **What does `st.stop()` do in the authentication guard?**
   It stops the script at that line, so nothing below it runs and nothing below it is drawn. A user who is not logged in only sees the warning, never the protected data.

3. **Why use `st.form()` instead of `st.text_input()` + `st.button()`?**
   Inside a form, typing does not re-run the script. Everything is sent together only when the submit button is pressed. Without a form, every keystroke in a field causes a rerun, and the username and password would be handled separately instead of as one login attempt.
