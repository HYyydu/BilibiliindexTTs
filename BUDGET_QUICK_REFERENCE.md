# Budget Quick Reference Card

## 🎯 Cheapest Options (Ranked)

| Rank | Option | Cost | Speed | Best For |
|------|--------|------|-------|----------|
| 🥇 **1** | **Current Mac (CPU)** | **$0** | 20-40 sec | Testing, development |
| 🥈 **2** | **Cloud Spot (Vast.ai)** | **$15-30/mo** | 2-5 sec | Production, low-medium use |
| 🥉 **3** | **Used GPU PC** | **$400-700** | 3-8 sec | High volume, long-term |

---

## 💡 Quick Decision

### **Start Here (Free):**
```bash
# Use your Mac with CPU mode
python api_server_example.py  # Edit to add: device="cpu"
```
**Cost:** $0  
**Time:** 20-40 seconds per generation

---

### **If Too Slow → Cloud Spot:**
1. Sign up: https://vast.ai
2. Rent RTX 4070/4090: $0.20-0.50/hour
3. Deploy your API
4. Use 2 hours/day = $15-30/month

**Cost:** $15-30/month  
**Time:** 2-5 seconds per generation

---

### **If High Usage → Build PC:**
- Buy used RTX 3060: $150-200
- Build budget PC: $400-700 total
- Break-even: 1-2 years vs cloud

**Cost:** $400-700 one-time  
**Time:** 3-8 seconds per generation

---

## 📊 Cost Comparison (1 Year)

| Option | Year 1 | Year 2 | Break-Even |
|--------|--------|--------|------------|
| **Mac (free)** | $0 | $0 | - |
| **Cloud Spot** | $180-360 | $360-720 | - |
| **Used PC** | $400-700 | $400-700 | 1-2 years |
| **ElevenLabs** | $264-1,188 | $528-2,376 | - |

---

## ✅ Recommended Path

1. **Week 1:** Test on Mac (free) ✅
2. **Month 1-3:** Cloud spot if needed ($15-30/mo) ✅
3. **Month 4+:** Build PC if high usage ($400-700) ✅

**Total first year: $180-360** (vs $264-1,188 for ElevenLabs)

---

## 🛒 Where to Buy

**Used GPUs:**
- eBay: "RTX 3060 12GB" ($150-200)
- Facebook Marketplace: Local deals
- r/hardwareswap: Reddit community

**Cloud GPU:**
- Vast.ai: Cheapest ($0.15-0.50/hour)
- RunPod: Easier setup ($0.20-0.60/hour)

---

## 💰 Money-Saving Tips

1. ✅ Test on Mac first (free)
2. ✅ Use cloud spot (5-10x cheaper than dedicated)
3. ✅ Buy used GPUs (50% cheaper)
4. ✅ Build budget PC (saves after 1-2 years)

---

**See `BUDGET_EQUIPMENT_GUIDE.md` for full details!**

