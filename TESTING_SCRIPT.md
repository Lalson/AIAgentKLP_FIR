# 🧪 AI Agent Testing Script

## **Testing the Stolen Bag Scenario**

### **Step 1: Open the Application**
1. Go to: **http://localhost:3003**
2. You should see the Kerala Police FIR Classification website
3. Look for the **blue chat button** 💬 in the bottom-right corner

### **Step 2: Test Stolen Bag Scenario**

#### **Test Case 1: Basic Theft Report**
**Action:** Click the chat button 💬
**Expected:** Chat window opens with AI greeting

**Type this message:** "My bag was stolen from the bus stand yesterday"
**Expected Response:** 
- AI acknowledges the theft
- Provides immediate guidance
- Suggests next steps
- **Look for:** Red badge on 🤖 button (autonomous action generated)

**Click the 🤖 button** to see autonomous actions
**Expected:** "Classify New FIR" action with HIGH priority

#### **Test Case 2: Investigation Help**
**Type:** "How should I investigate this stolen bag case?"
**Expected Response:**
- Investigation planning guidance
- Evidence collection suggestions
- Witness identification help
- **Look for:** "Investigation Planning" action generated

#### **Test Case 3: Legal Guidance**
**Type:** "What are my rights in this stolen bag case?"
**Expected Response:**
- Victim rights explanation
- Police procedure guidance
- Legal recourse options

### **Step 3: Test Autonomous Actions**

#### **Action Execution Test:**
1. **Click 🤖 button** (if you see red badge)
2. **Find** "Classify New FIR" action
3. **Click "Execute"** button
4. **Watch:** Status changes from "Pending" → "In Progress" → "Completed"
5. **Check:** New message sent to AI about action execution

#### **Action Dismissal Test:**
1. **Find** any action in the list
2. **Click "Dismiss"** button
3. **Verify:** Action disappears from list

### **Step 4: Test Analytics Dashboard**

#### **Analytics Access:**
1. **Click 📊 button** in chat header
2. **Expected:** Analytics dashboard opens

#### **Check Analytics Data:**
- **Total Messages:** Should show 1,247
- **Active Sessions:** Should show 89
- **User Satisfaction:** Should show 94%
- **Daily Usage Chart:** Should show bar chart
- **Top Topics:** Should list conversation topics
- **Autonomous Actions:** Should show action statistics

### **Step 5: Test Settings Panel**

#### **Settings Access:**
1. **Click ⚙️ button** in chat header
2. **Expected:** Settings panel opens

#### **Test Settings Changes:**
1. **Change Language:** English → Malayalam
2. **Change Expertise:** Beginner → Expert
3. **Change Role:** Officer → Supervisor
4. **Toggle Notifications:** On/Off
5. **Click "Save & Close"**

#### **Verify Settings Persistence:**
1. **Close and reopen** settings
2. **Check:** Changes should be saved

### **Step 6: Test Context Awareness**

#### **Multi-turn Conversation:**
1. **Type:** "I need help with FIR classification"
2. **Wait for response**
3. **Type:** "It's about a stolen bag"
4. **Expected:** AI should remember the context and provide relevant help

#### **Session Memory:**
1. **Send 5-6 messages** about different topics
2. **Look for:** "Session Summary" action to appear
3. **Expected:** AI suggests generating conversation summary

### **Step 7: Test Notification System**

#### **Badge Notifications:**
1. **Look for red badges** on:
   - Chat button (floating)
   - 🤖 button (in chat header)
2. **Badge numbers** should show pending actions count
3. **Badge updates** when actions are generated/dismissed

### **Step 8: Test Responsive Design**

#### **Mobile Testing:**
1. **Open browser dev tools** (F12)
2. **Toggle device toolbar** (mobile view)
3. **Test on different screen sizes:**
   - iPhone (375px)
   - iPad (768px)
   - Desktop (1200px+)

#### **Check Mobile Features:**
- Chat button accessible
- Panels scroll properly
- Touch interactions work
- Text readable on small screens

## **Expected Results Checklist**

### **✅ What Should Work:**
- [ ] Chat interface opens and responds
- [ ] Stolen bag queries generate relevant responses
- [ ] Autonomous actions appear with red badges
- [ ] Actions execute and show status changes
- [ ] Analytics dashboard displays mock data
- [ ] Settings panel saves preferences
- [ ] Notification badges appear and update
- [ ] Context awareness works across messages
- [ ] Multi-panel navigation functions
- [ ] Responsive design works on mobile

### **⚠️ Known Limitations:**
- Mock AI responses (unless OpenAI API key configured)
- Mock analytics data (not real-time)
- Actions are simulated (2-second delay)
- No real backend integration yet

## **Troubleshooting**

### **If Chat Button Doesn't Appear:**
- Check browser console for errors (F12)
- Refresh the page
- Clear browser cache

### **If Actions Don't Generate:**
- Try different trigger phrases
- Check if messages are being sent
- Look for console errors

### **If Panels Don't Open:**
- Check z-index issues
- Try clicking different areas
- Refresh the page

## **Test Results Recording**

**Please record your findings:**

### **Working Features:**
- [ ] Chat functionality
- [ ] Autonomous actions
- [ ] Analytics dashboard
- [ ] Settings panel
- [ ] Notifications
- [ ] Context awareness
- [ ] Mobile responsiveness

### **Issues Found:**
- [ ] Any bugs or errors
- [ ] UI/UX problems
- [ ] Performance issues
- [ ] Missing features

### **Improvement Suggestions:**
- [ ] Additional features needed
- [ ] UI/UX improvements
- [ ] Functionality enhancements

---

## **🎯 Ready to Test!**

**Follow this script step-by-step and let me know:**
1. What works perfectly ✅
2. What needs fixing 🔧
3. Any bugs you encounter 🐛
4. Additional features you'd like 🚀

**The AI Agent is ready for your testing!** 🤖✨ 