# Project Schedule: iOS Voice Clone Chat App

## 🎯 Project Goal

Create an iOS app that allows users to:
1. **Clone their voice** (one-time registration)
2. **Chat with GPT** (like ChatGPT)
3. **Hear responses in their cloned voice**

---

## 📅 4-Week Timeline

### **Week 1: Backend API Setup** (5-7 days)

**Goal:** Get the backend server running with voice cloning + GPT integration

#### Day 1-2: Backend Server Foundation
- [ ] **Set up FastAPI server**
  - Use `api_server_example.py` as starting point
  - Test basic endpoints (`/health`, `/`)
  - Verify dependencies installed
- [ ] **Set up project structure**
  - Create directories: `voices/`, `outputs/`
  - Set up environment variables
  - Configure CORS for iOS
- [ ] **Test IndexTTS model loading**
  - Verify model loads correctly
  - Test basic TTS generation
  - Confirm it works (CPU mode if on Mac)

**Deliverable:** Working FastAPI server with health check

---

#### Day 3-4: Voice Registration API
- [ ] **Implement `/api/voice/register` endpoint**
  - Accept audio upload (WAV format)
  - Validate audio (duration, format, quality)
  - Save to `voices/{user_id}_voice.wav`
  - Extract and cache voice features (optional optimization)
  - Return success/error response
- [ ] **Test voice registration**
  - Test with sample audio files
  - Verify files are saved correctly
  - Test error handling (invalid files, etc.)

**Deliverable:** Voice registration API working

---

#### Day 5-6: GPT Integration
- [ ] **Set up OpenAI API**
  - Get API key
  - Install `openai` package
  - Test basic chat completion
- [ ] **Implement `/api/chat/voice` endpoint**
  - Accept user message + user_id
  - Call OpenAI API (GPT-3.5-turbo or GPT-4)
  - Generate speech from GPT response using IndexTTS
  - Return both text and audio (base64)
- [ ] **Test end-to-end flow**
  - Register a voice
  - Send a chat message
  - Receive audio response

**Deliverable:** Complete chat flow working (GPT → TTS → Audio)

---

#### Day 7: Optimization & Testing
- [ ] **Apply Phase 1 optimizations**
  - Verify `num_beams=1` is used (already done)
  - Test generation speed (should be 2-5 seconds)
- [ ] **Add error handling**
  - Handle API failures gracefully
  - Add proper error messages
  - Log errors for debugging
- [ ] **Documentation**
  - Document API endpoints
  - Create API test script (using curl/Postman)
  - Test all endpoints

**Deliverable:** Stable, optimized backend API

---

### **Week 2: iOS App - Basic UI & Voice Registration** (5-7 days)

**Goal:** Build iOS app UI and voice recording/registration

#### Day 8-9: iOS Project Setup
- [ ] **Create iOS project**
  - New Xcode project (iOS 15+)
  - Set up SwiftUI or UIKit
  - Configure Info.plist (microphone permissions)
  - Set up networking (URLSession)
- [ ] **Design app structure**
  - Navigation structure
  - Screen flow (Onboarding → Voice Setup → Chat)
  - UI wireframes/sketches
- [ ] **Set up networking layer**
  - Create API client class
  - Define API endpoints
  - Handle HTTP requests/responses

**Deliverable:** iOS project skeleton ready

---

#### Day 10-11: Voice Recording & Upload
- [ ] **Implement voice recording**
  - Use `AVAudioRecorder`
  - Record 3-5 seconds of audio
  - Show recording UI (waveform, timer)
  - Save to temporary file
- [ ] **Implement audio upload**
  - Convert audio to WAV format (22050 Hz, mono)
  - Create multipart form data
  - Upload to `/api/voice/register`
  - Handle upload progress
  - Show success/error feedback
- [ ] **Test voice registration**
  - Record voice sample
  - Upload to backend
  - Verify it's registered

**Deliverable:** Voice recording and registration working

---

#### Day 12-13: Basic Chat UI
- [ ] **Design chat interface**
  - Message list (user + assistant)
  - Input field
  - Send button
  - Loading indicators
- [ ] **Implement chat API calls**
  - Call `/api/chat/voice` endpoint
  - Display GPT response text
  - Show loading state
  - Handle errors
- [ ] **Test basic chat**
  - Send a message
  - Receive GPT response
  - Display in chat UI

**Deliverable:** Basic chat functionality (text only, no audio yet)

---

#### Day 14: Audio Playback
- [ ] **Implement audio playback**
  - Decode base64 audio from API
  - Save to temporary file
  - Use `AVAudioPlayer` to play
  - Handle playback controls (play/pause)
  - Show playback UI
- [ ] **Test complete flow**
  - Register voice → Chat → Hear audio response
  - Verify everything works end-to-end

**Deliverable:** Complete MVP: Voice registration + Chat + Audio playback

---

### **Week 3: Polish & Enhancements** (5-7 days)

**Goal:** Improve UX, add features, optimize performance

#### Day 15-16: UX Improvements
- [ ] **Improve voice recording**
  - Add instructions ("Speak clearly for 3-5 seconds")
  - Show audio waveform during recording
  - Allow re-recording
  - Playback recorded sample before upload
- [ ] **Enhance chat UI**
  - Better message bubbles
  - Avatar images
  - Timestamps
  - Smooth animations
  - Pull to refresh
- [ ] **Add loading states**
  - Show loading indicator during TTS generation
  - Estimate wait time
  - Cancel request option

**Deliverable:** Polished UI/UX

---

#### Day 17-18: Conversation Management
- [ ] **Implement conversation history**
  - Store conversation messages locally (UserDefaults/CoreData)
  - Load previous conversations
  - Continue conversations
  - Clear/delete conversations
- [ ] **Backend: Conversation context**
  - Store conversation history per user (database/cache)
  - Send conversation context to GPT API
  - Maintain context across messages
- [ ] **Test conversation continuity**
  - Multiple messages in same conversation
  - Context maintained correctly

**Deliverable:** Conversation history working

---

#### Day 19-20: Error Handling & Edge Cases
- [ ] **Handle network errors**
  - No internet connection
  - Timeout errors
  - Server errors
  - Show user-friendly error messages
  - Retry logic
- [ ] **Handle audio errors**
  - Audio playback failures
  - Format errors
  - Corrupted audio
- [ ] **Edge cases**
  - Very long messages
  - Empty messages
  - Voice not registered
  - Audio quality issues

**Deliverable:** Robust error handling

---

#### Day 21: Testing & Bug Fixes
- [ ] **Test on different devices**
  - iPhone (various models)
  - iPad
  - Different iOS versions
- [ ] **Performance testing**
  - Memory usage
  - App size
  - Battery usage
  - Network efficiency
- [ ] **Bug fixes**
  - Fix any issues found
  - Optimize performance
  - Clean up code

**Deliverable:** Stable, tested app

---

### **Week 4: Deployment & Launch Prep** (5-7 days)

**Goal:** Deploy backend, prepare app for App Store

#### Day 22-23: Backend Deployment
- [ ] **Choose cloud provider**
  - AWS / GCP / Azure
  - Select instance type (GPU required)
  - Estimate costs
- [ ] **Deploy backend**
  - Set up server instance
  - Install dependencies
  - Configure environment variables
  - Set up domain/SSL
  - Test from iOS device
- [ ] **Set up monitoring**
  - Logging (errors, performance)
  - Uptime monitoring
  - Usage metrics

**Deliverable:** Backend deployed and accessible

---

#### Day 24-25: Security & Authentication
- [ ] **Implement authentication**
  - User registration/login (or use anonymous ID)
  - JWT tokens or API keys
  - Secure API endpoints
- [ ] **Add security measures**
  - Rate limiting
  - Input validation
  - Encrypt voice samples at rest
  - HTTPS only
- [ ] **Privacy considerations**
  - Privacy policy
  - Data retention policy
  - User data deletion

**Deliverable:** Secure, production-ready backend

---

#### Day 26-27: App Store Preparation
- [ ] **App Store assets**
  - App icon
  - Screenshots
  - App description
  - Privacy policy URL
- [ ] **App Store configuration**
  - Bundle ID
  - App capabilities
  - Info.plist settings
  - Required permissions (microphone)
- [ ] **TestFlight setup**
  - Build app for TestFlight
  - Invite beta testers
  - Collect feedback

**Deliverable:** App ready for TestFlight/App Store

---

#### Day 28: Final Testing & Launch
- [ ] **End-to-end testing**
  - Complete user flow
  - All features working
  - Performance acceptable
- [ ] **Documentation**
  - User guide
  - Developer documentation
  - API documentation
- [ ] **Launch checklist**
  - Backend monitoring
  - Error tracking
  - User analytics
  - Support contact

**Deliverable:** App ready to launch! 🚀

---

## 📋 Detailed Task Breakdown

### Backend Tasks

#### 1. **API Server** (`api_server_example.py`)
- ✅ Already created
- ⚙️ Need to: Customize for your needs
- ⚙️ Add: Error handling, logging, monitoring

#### 2. **Voice Registration Endpoint**
```python
POST /api/voice/register
- Accept: multipart/form-data (user_id, audio file)
- Validate: audio format, duration, quality
- Save: voices/{user_id}_voice.wav
- Return: success/failure
```

#### 3. **Chat Endpoint**
```python
POST /api/chat/voice
- Accept: JSON {user_message, user_id}
- Process: GPT API → TTS → Audio
- Return: {text, audio_base64}
```

#### 4. **Database (Optional but Recommended)**
- Store: user_id, voice_path, conversation_history
- Use: SQLite (simple) or PostgreSQL (scalable)

---

### iOS Tasks

#### 1. **Voice Recording Screen**
- Record button
- Audio waveform visualization
- Timer (3-5 seconds)
- Playback button
- Upload button

#### 2. **Chat Screen**
- Message list (UITableView/List)
- Input field + Send button
- Loading indicator
- Audio playback controls

#### 3. **API Client**
```swift
class VoiceChatAPI {
    func registerVoice(userId: String, audioURL: URL)
    func chatWithVoice(userMessage: String, userId: String)
}
```

#### 4. **Audio Handling**
- Record audio (AVAudioRecorder)
- Convert to WAV format
- Play audio (AVAudioPlayer)
- Handle interruptions

---

## 🛠️ Technical Stack

### Backend:
- **Framework:** FastAPI (Python)
- **TTS:** IndexTTS2
- **LLM:** OpenAI API (GPT-3.5-turbo or GPT-4)
- **Server:** GPU instance (AWS EC2 g4dn.xlarge or similar)
- **Database:** PostgreSQL (or SQLite for MVP)

### iOS:
- **Language:** Swift
- **Framework:** SwiftUI or UIKit
- **Networking:** URLSession
- **Audio:** AVAudioRecorder, AVAudioPlayer
- **Minimum iOS:** iOS 15.0+

---

## 📦 Deliverables by Week

### Week 1:
- ✅ Working backend API server
- ✅ Voice registration endpoint
- ✅ GPT + TTS integration
- ✅ API documentation

### Week 2:
- ✅ iOS app project
- ✅ Voice recording & upload
- ✅ Chat UI
- ✅ Audio playback
- ✅ **MVP complete!**

### Week 3:
- ✅ Polished UI/UX
- ✅ Conversation history
- ✅ Error handling
- ✅ Tested on multiple devices

### Week 4:
- ✅ Backend deployed to cloud
- ✅ Security & authentication
- ✅ App Store ready
- ✅ **Ready to launch!**

---

## 🎯 Milestones

### Milestone 1: Backend Working (End of Week 1)
- [ ] Can register a voice via API
- [ ] Can chat and get audio response
- [ ] Response time < 5 seconds

### Milestone 2: iOS MVP (End of Week 2)
- [ ] Can record and register voice in iOS app
- [ ] Can chat with GPT
- [ ] Can hear responses in cloned voice
- [ ] **MVP Complete!**

### Milestone 3: Production Ready (End of Week 4)
- [ ] Backend deployed
- [ ] App in TestFlight
- [ ] Ready for App Store submission

---

## 💰 Estimated Costs

### Development (One-time):
- **Backend development:** 1 week (your time)
- **iOS development:** 2-3 weeks (your time)
- **Total:** 3-4 weeks of work

### Ongoing (Monthly):
- **Cloud server:** $500-1000/month (GPU instance)
- **OpenAI API:** $200-500/month (depending on usage)
- **Total:** ~$700-1500/month

**Optimization:** Use GPT-3.5-turbo instead of GPT-4 to save costs.

---

## 🚀 Quick Start Checklist

### Day 1: Get Started Immediately

**Backend:**
- [ ] Open `api_server_example.py`
- [ ] Review the code
- [ ] Install dependencies: `pip install fastapi uvicorn python-multipart openai`
- [ ] Test server: `python api_server_example.py`
- [ ] Test with curl (see IOS_QUICK_START.md)

**iOS:**
- [ ] Create new Xcode project
- [ ] Set up basic navigation
- [ ] Add microphone permission in Info.plist
- [ ] Create API client class structure

---

## 📚 Resources You'll Need

### Already Created:
- ✅ `api_server_example.py` - Backend server template
- ✅ `IOS_DEPLOYMENT_GUIDE.md` - Detailed iOS integration guide
- ✅ `IOS_QUICK_START.md` - Quick reference
- ✅ Phase 1 optimizations (num_beams=1) - Faster generation

### External Resources:
- OpenAI API key (get from https://platform.openai.com)
- Cloud account (AWS/GCP/Azure) for deployment
- Apple Developer account ($99/year) for App Store

---

## 🎯 Success Criteria

### MVP (Week 2):
- ✅ User can record their voice
- ✅ Voice is registered on server
- ✅ User can chat with GPT
- ✅ User hears responses in their voice
- ✅ End-to-end flow works

### Production (Week 4):
- ✅ Backend deployed and stable
- ✅ App in TestFlight
- ✅ Response time < 5 seconds
- ✅ Error handling robust
- ✅ Ready for App Store

---

## 🐛 Common Issues & Solutions

### Issue 1: Slow Generation
**Solution:** Verify Phase 1 optimizations are active (num_beams=1)

### Issue 2: MPS Memory Error (Mac)
**Solution:** Use `--cpu` flag: `python api_server_example.py --cpu`

### Issue 3: API Connection Failed
**Solution:** Check CORS settings, verify server is accessible

### Issue 4: Audio Playback Issues (iOS)
**Solution:** Check audio format (WAV, 22050 Hz), verify AVAudioSession

---

## ✅ Next Steps (Start Today!)

1. **Today:** Review `api_server_example.py` and test it locally
2. **Tomorrow:** Start iOS project setup
3. **This Week:** Get backend working end-to-end
4. **Next Week:** Get iOS MVP working

---

## 📞 Need Help?

Refer to these guides:
- `IOS_DEPLOYMENT_GUIDE.md` - Complete implementation guide
- `IOS_QUICK_START.md` - Quick reference
- `api_server_example.py` - Working backend example
- `MPS_MEMORY_FIX.md` - Mac troubleshooting

---

**You have everything you need to get started! 🚀**

**Start with Day 1 tasks today!**

