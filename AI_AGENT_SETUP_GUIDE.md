# 🤖 AI Agent Setup Guide

## Overview
This guide will help you set up the AI Agent with real AI backend integration (OpenAI) for the Kerala Police FIR Classification System.

## 🚀 Quick Start

### 1. Get OpenAI API Key
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign up or log in to your account
3. Click "Create new secret key"
4. Copy the API key (starts with `sk-`)

### 2. Configure Environment
1. Navigate to the web app directory:
   ```bash
   cd kerala-police-fir-webapp
   ```

2. Create a `.env` file in the root directory:
   ```bash
   touch .env
   ```

3. Add your OpenAI API key:
   ```env
   REACT_APP_OPENAI_API_KEY=sk-your-api-key-here
   ```

4. Restart the development server:
   ```bash
   npm start
   ```

## ✅ Verification

### Test AI Integration
1. Open the web app in your browser
2. Click the chat button (💬) in the bottom-right corner
3. Type a message like "Hello" or "Help with FIR classification"
4. You should see a real AI response from OpenAI (not mock responses)

### Check Console
- Open browser developer tools (F12)
- Look for console messages:
  - ✅ "Using OpenAI API" - Real AI is working
  - ⚠️ "Using mock AI responses" - No API key configured

## 🔧 Configuration Options

### AI Model Settings
You can customize the AI behavior by modifying `src/config/ai.ts`:

```typescript
export const AI_CONFIG = {
  OPENAI: {
    MODEL: 'gpt-3.5-turbo',        // or 'gpt-4' for better responses
    MAX_TOKENS: 500,               // Response length limit
    TEMPERATURE: 0.7,              // Creativity level (0-1)
  }
};
```

### System Prompts
Customize AI behavior by editing system prompts in `src/config/ai.ts`:

```typescript
export const SYSTEM_PROMPTS = {
  FIR_CLASSIFICATION: `Your custom prompt here...`,
  CRIME_ANALYSIS: `Your custom prompt here...`,
  GENERAL_SUPPORT: `Your custom prompt here...`
};
```

## 🛡️ Security Considerations

### Production Deployment
For production use, consider these security measures:

1. **Backend Proxy**: Don't expose API keys in frontend
2. **Rate Limiting**: Implement API call limits
3. **User Authentication**: Require login for AI features
4. **Input Validation**: Sanitize user inputs

### Environment Variables
- Never commit `.env` files to version control
- Use different API keys for development/production
- Rotate API keys regularly

## 🔍 Troubleshooting

### Common Issues

#### 1. "Using mock AI responses"
**Cause**: No OpenAI API key configured
**Solution**: 
- Check if `.env` file exists
- Verify API key format: `sk-...`
- Restart development server

#### 2. "OpenAI API error: 401"
**Cause**: Invalid API key
**Solution**:
- Verify API key is correct
- Check if API key has sufficient credits
- Ensure account is active

#### 3. "OpenAI API error: 429"
**Cause**: Rate limit exceeded
**Solution**:
- Wait a few minutes
- Upgrade OpenAI plan
- Implement rate limiting

#### 4. "Failed to get AI response"
**Cause**: Network or API issues
**Solution**:
- Check internet connection
- Verify OpenAI service status
- Check browser console for details

### Debug Mode
Enable detailed logging by adding to `.env`:
```env
REACT_APP_DEBUG=true
```

## 📊 Usage Monitoring

### API Usage Tracking
Monitor your OpenAI API usage:
1. Visit [OpenAI Usage Dashboard](https://platform.openai.com/usage)
2. Check token consumption
3. Monitor costs

### Cost Optimization
- Use `gpt-3.5-turbo` for most queries (cheaper)
- Limit `max_tokens` to reduce costs
- Implement caching for repeated queries

## 🔄 Alternative AI Backends

### Claude Integration
To use Claude instead of OpenAI:

1. Get Claude API key from [Anthropic Console](https://console.anthropic.com/)
2. Add to `.env`:
   ```env
   REACT_APP_CLAUDE_API_KEY=your-claude-key
   ```
3. Update `src/config/ai.ts` to prioritize Claude

### Custom AI Backend
To use your own AI backend:

1. Set up your AI service
2. Add endpoint to `.env`:
   ```env
   REACT_APP_CUSTOM_AI_ENDPOINT=https://your-ai-service.com/api
   ```
3. Implement `sendToCustomAI()` in `chatAPI.ts`

## 📚 Advanced Features

### Context Awareness
The AI agent maintains context across conversations:
- User preferences (language, role, expertise)
- Session history
- Conversation topics
- Previous interactions

### User Preferences
Configure AI behavior through settings:
- Language: English/Malayalam
- Expertise: Beginner/Intermediate/Expert
- Role: Officer/Supervisor/Admin
- Features: Notifications, auto-suggestions

### Analytics Integration
Track AI usage and performance:
- Message count
- Response times
- User satisfaction
- Error rates

## 🎯 Next Steps

After setting up the AI backend:

1. **Test thoroughly** with various queries
2. **Customize prompts** for your specific needs
3. **Monitor usage** and costs
4. **Gather feedback** from users
5. **Iterate and improve** based on usage patterns

## 📞 Support

If you encounter issues:
1. Check this guide first
2. Review browser console for errors
3. Verify API key and configuration
4. Test with simple queries
5. Contact support if needed

---

**Happy AI Agent Development! 🤖✨** 