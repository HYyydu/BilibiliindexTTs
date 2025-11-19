# Budget Equipment Guide: Best Value for IndexTTS API

## 🎯 Goal

Get IndexTTS API running fast at the **lowest possible cost**.

---

## 💰 Budget Options (Cheapest to Most Expensive)

### Option 1: **Free - Optimize Current Mac** ⭐ **START HERE**

**Cost:** $0  
**Speed:** 20-40 seconds (acceptable for testing)  
**Best for:** Testing, development, low-volume use

**What to do:**

1. **Use CPU mode** (more stable on 8GB):
   ```bash
   # Edit api_server_example.py, add:
   device="cpu"
   ```

2. **Close all other apps** to free up RAM

3. **Use optimized settings:**
   ```python
   tts_model.infer_generator(
       ...,
       num_beams=1,  # Already default
       max_text_tokens_per_segment=60,  # Smaller chunks
       max_mel_tokens=300,  # Faster
   )
   ```

4. **Process shorter texts** (split long texts into chunks)

**Expected:** 20-40 seconds per 30-second audio

**Verdict:** ✅ **Free, works for testing!** Use this first before spending money.

---

### Option 2: **Cloud GPU Spot Instances** ⭐⭐ **BEST VALUE**

**Cost:** $0.10-0.50/hour (~$7-36/month if used 2 hours/day)  
**Speed:** 2-5 seconds  
**Best for:** Production API, occasional use, testing

**Recommended Services:**

#### A. **Vast.ai** (Cheapest)

**Setup:**
1. Sign up at https://vast.ai
2. Search for: "RTX 4090" or "RTX 4070"
3. Filter: Spot instances, < $0.50/hour
4. Deploy Docker container with your API

**Cost:**
- RTX 4090: ~$0.30-0.50/hour
- RTX 4070: ~$0.20-0.35/hour
- RTX 3060: ~$0.15-0.25/hour

**Monthly cost (2 hours/day):**
- RTX 4090: ~$18-30/month
- RTX 4070: ~$12-21/month
- RTX 3060: ~$9-15/month

**Pros:**
- ✅ Very cheap
- ✅ Best GPUs available
- ✅ Pay only when using
- ✅ No hardware to maintain

**Cons:**
- ⚠️ Can be interrupted (spot instances)
- ⚠️ Need to set up each time (or use persistent storage)
- ⚠️ Requires some technical setup

**Verdict:** ✅✅✅ **Best value for production!** $10-30/month vs $22-330/month for ElevenLabs.

#### B. **RunPod** (Easy Setup)

**Cost:** Similar to Vast.ai, slightly more expensive

**Pros:**
- ✅ Easier setup than Vast.ai
- ✅ Better UI
- ✅ Persistent storage options

**Cons:**
- ⚠️ Slightly more expensive

**Verdict:** ✅✅ **Good if you want easier setup**

#### C. **AWS/GCP Spot Instances** (Enterprise)

**Cost:** ~$0.20-0.80/hour

**Pros:**
- ✅ More reliable than Vast.ai
- ✅ Better support
- ✅ Enterprise features

**Cons:**
- ⚠️ More expensive
- ⚠️ More complex setup

**Verdict:** ✅ **Good for businesses**

---

### Option 3: **Used GPU + Budget PC** ⭐⭐ **ONE-TIME COST**

**Cost:** $300-800 (one-time)  
**Speed:** 3-8 seconds  
**Best for:** High-volume use, long-term savings

**Budget Build ($300-500):**

**Parts:**
- **Used RTX 3060 12GB:** $150-200 (eBay, Facebook Marketplace)
- **Budget CPU:** Ryzen 5 3600 (used): $50-80
- **Motherboard:** B450 (used): $40-60
- **RAM:** 16GB DDR4: $30-40
- **PSU:** 600W (used): $30-40
- **Case:** $20-30
- **Storage:** 500GB SSD: $30-40

**Total: ~$350-490**

**Better Build ($500-800):**

**Parts:**
- **Used RTX 3070/4060:** $250-350
- **Better CPU:** Ryzen 5 5600: $80-100
- **Better motherboard:** B550: $60-80
- **RAM:** 32GB DDR4: $60-80
- **PSU:** 750W: $50-60
- **Case:** $30-40
- **Storage:** 1TB SSD: $50-60

**Total: ~$580-770**

**Where to buy:**
- **eBay:** Used GPUs, search "RTX 3060" or "RTX 3070"
- **Facebook Marketplace:** Local deals
- **r/hardwareswap:** Reddit community
- **Newegg:** Refurbished parts

**Expected Performance:**
- RTX 3060: 3-8 seconds per 30-second audio
- RTX 3070: 2-5 seconds per 30-second audio

**Break-even vs Cloud:**
- Cloud at $20/month = $240/year
- PC at $500 = **Break-even in 2 years**
- After 2 years: **PC is free!**

**Verdict:** ✅✅ **Best for high-volume or long-term use!**

---

### Option 4: **Upgrade Mac RAM** ⚠️ **NOT POSSIBLE**

**Cost:** N/A (RAM is soldered on M3 MacBook Pro)  
**Alternative:** Buy new Mac with 16GB+ RAM

**Cost:** $200-400 more than your current Mac  
**Speed:** 10-20 seconds

**Verdict:** ❌ **Not cost-effective** - better to build PC or use cloud.

---

### Option 5: **Cloud GPU Monthly** (No Interruptions)

**Cost:** $200-650/month  
**Speed:** 2-5 seconds  
**Best for:** Production API, 24/7 uptime needed

**Services:**
- **AWS g4dn.xlarge:** ~$500/month
- **GCP n1-standard-4 + GPU:** ~$400-600/month
- **RunPod Dedicated:** ~$200-400/month

**Verdict:** ⚠️ **Expensive** - only if you need 24/7 uptime and can't use spot instances.

---

## 📊 Cost Comparison (1 Year)

| Option | Initial Cost | Monthly Cost | Year 1 Total | Year 2 Total | Best For |
|-------|-------------|--------------|--------------|--------------|----------|
| **Current Mac (CPU)** | $0 | $0 | **$0** | **$0** | Testing |
| **Cloud Spot (2hr/day)** | $0 | $15-30 | **$180-360** | **$360-720** | Production |
| **Used GPU PC** | $400-700 | $0 | **$400-700** | **$400-700** | High volume |
| **Cloud Monthly** | $0 | $200-650 | **$2,400-7,800** | **$4,800-15,600** | Enterprise |
| **ElevenLabs API** | $0 | $22-330 | **$264-3,960** | **$528-7,920** | Comparison |

**Winner by use case:**

- **Testing/Development:** Current Mac (free) ✅
- **Low Volume (< 100K chars/month):** Cloud Spot ($15-30/month) ✅✅✅
- **Medium Volume (100K-500K chars/month):** Used GPU PC ($400-700 one-time) ✅✅
- **High Volume (> 500K chars/month):** Used GPU PC (saves $2,000+/year) ✅✅✅
- **Need 24/7 Uptime:** Cloud Monthly ($200-650/month) ⚠️

---

## 🎯 Recommended Path (Budget-Conscious)

### Phase 1: **Test for Free** (Week 1)

1. **Use your current Mac** with CPU mode
2. **Test the API** - make sure it works
3. **Test with iOS app** - verify integration
4. **Measure actual usage** - how much do you really need?

**Cost:** $0  
**Time:** 1 week

---

### Phase 2: **Cloud Spot for Production** (Month 1-3)

1. **Sign up for Vast.ai** or RunPod
2. **Deploy API server** on spot instance
3. **Test performance** - should be 2-5 seconds
4. **Monitor costs** - track actual usage

**Cost:** $10-30/month  
**Time:** 1-2 days setup

**Why this first:**
- ✅ Very cheap
- ✅ No hardware investment
- ✅ Can test if it's worth it
- ✅ Easy to cancel

---

### Phase 3: **Build Budget PC** (Month 4+)

**Only if:**
- You're using > 2 hours/day on cloud
- Monthly cloud cost > $30
- You want long-term savings

**Build used GPU PC:**
- **Budget:** $400-700
- **Break-even:** 1-2 years vs cloud
- **After break-even:** Free!

**Cost:** $400-700 one-time  
**Time:** 1-2 weeks (buying parts, building)

---

## 💡 Money-Saving Tips

### 1. **Start with Free (Current Mac)**
- Test everything first
- Don't spend until you know you need it

### 2. **Use Cloud Spot Instances**
- 5-10x cheaper than dedicated
- Pay only when using
- Can stop anytime

### 3. **Buy Used GPUs**
- RTX 3060/3070 are great value
- Check eBay, Facebook Marketplace
- Look for "tested, working" listings

### 4. **Build Budget PC**
- Used parts save 50-70%
- Don't need latest gen
- RTX 3060 is plenty fast

### 5. **Optimize API Usage**
- Cache voice features
- Batch requests when possible
- Use shorter audio segments

### 6. **Compare to ElevenLabs**
- If you use > 100K chars/month → Cloud spot is cheaper
- If you use > 500K chars/month → PC is much cheaper

---

## 🛠️ Step-by-Step: Cheapest Setup

### Step 1: Test on Mac (Free)

```bash
# Edit api_server_example.py
# Add: device="cpu"

# Start server
python api_server_example.py

# Test from iOS app
# Change baseURL to: "http://your-mac-ip:8000/api"
```

**Cost:** $0  
**Time:** 30 minutes

---

### Step 2: Deploy to Vast.ai (Cheapest Cloud)

**A. Sign up:**
1. Go to https://vast.ai
2. Create account
3. Add payment method

**B. Find GPU:**
1. Search: "RTX 4090" or "RTX 4070"
2. Filter: Spot instances, < $0.50/hour
3. Sort by: Price (lowest first)

**C. Deploy:**
1. Click "Rent"
2. Choose: "Jupyter" or "SSH"
3. Upload your code
4. Install dependencies
5. Start API server

**D. Connect iOS app:**
```swift
let baseURL = "http://your-vast-ip:8000/api"
```

**Cost:** $0.15-0.50/hour = $10-30/month (2 hours/day)  
**Time:** 2-4 hours setup

---

### Step 3: Build Budget PC (If Needed)

**A. Buy used GPU:**
- eBay: Search "RTX 3060 12GB"
- Price: $150-200
- Check: "Tested, working" listings

**B. Buy other parts:**
- CPU: Ryzen 5 3600 (used): $50-80
- Motherboard: B450 (used): $40-60
- RAM: 16GB DDR4: $30-40
- PSU: 600W: $30-40
- Case: $20-30
- Storage: 500GB SSD: $30-40

**C. Build:**
1. Assemble PC (YouTube tutorials)
2. Install Ubuntu/Debian
3. Install Python, dependencies
4. Deploy API server

**Cost:** $350-500 total  
**Time:** 1-2 weeks (buying + building)

---

## 📈 ROI Calculator

### Scenario 1: Low Usage (50K chars/month)

**ElevenLabs:** $5/month = $60/year  
**Cloud Spot:** $15/month = $180/year  
**PC:** $500 one-time

**Winner:** ElevenLabs (cheaper for low usage)

---

### Scenario 2: Medium Usage (200K chars/month)

**ElevenLabs:** $22/month = $264/year  
**Cloud Spot:** $20/month = $240/year  
**PC:** $500 one-time

**Year 1:** Cloud Spot wins ($240 vs $264)  
**Year 2:** PC wins ($500 vs $480)  
**Year 3+:** PC wins big ($500 vs $720+)

**Winner:** Cloud Spot short-term, PC long-term

---

### Scenario 3: High Usage (1M chars/month)

**ElevenLabs:** $99/month = $1,188/year  
**Cloud Spot:** $30/month = $360/year  
**PC:** $500 one-time

**Year 1:** Cloud Spot wins ($360 vs $1,188)  
**Year 2:** PC wins ($500 vs $720)  
**Year 3+:** PC wins huge ($500 vs $1,080+)

**Winner:** PC after 1.5 years

---

## ✅ Final Recommendations

### **Best Budget Strategy:**

1. **Week 1:** Test on current Mac (free) ✅
2. **Month 1-3:** Use cloud spot ($15-30/month) ✅✅
3. **Month 4+:** Build budget PC if usage is high ($400-700 one-time) ✅✅✅

### **By Budget:**

- **$0 budget:** Use current Mac, optimize settings
- **$10-30/month:** Cloud spot instances (Vast.ai)
- **$400-700 one-time:** Build used GPU PC (best long-term)

### **By Usage:**

- **< 50K chars/month:** Current Mac or ElevenLabs
- **50K-200K chars/month:** Cloud spot ($15-30/month)
- **> 200K chars/month:** Build PC ($400-700) - saves money after 1-2 years

---

## 🎯 Quick Decision Tree

```
Start Here: Test on current Mac (free)
    │
    ├─ Works for you? → ✅ Done! (Free)
    │
    └─ Too slow?
        │
        ├─ Low usage (< 100K/month)?
        │   └─ → Cloud spot ($15-30/month) ✅
        │
        └─ High usage (> 100K/month)?
            │
            ├─ Short-term (< 1 year)?
            │   └─ → Cloud spot ($15-30/month) ✅
            │
            └─ Long-term (> 1 year)?
                └─ → Build PC ($400-700) ✅✅✅
```

---

## 💰 Bottom Line

**Cheapest option:** Current Mac (free) - use for testing  
**Best value short-term:** Cloud spot ($15-30/month)  
**Best value long-term:** Used GPU PC ($400-700 one-time)

**My recommendation:**
1. ✅ Test on Mac first (free)
2. ✅ Use cloud spot for production ($15-30/month)
3. ✅ Build PC after 6-12 months if usage is high

**Total first-year cost: $180-360** (vs $264-1,188 for ElevenLabs)

You'll save money AND get better quality! 🚀

