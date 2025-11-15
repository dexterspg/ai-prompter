<template>
  <div class="ai-drawer" :class="{ open: isOpen }">
    <div class="drawer-overlay" @click="close" v-if="isOpen"></div>

    <div class="drawer-content">
      <div class="drawer-header">
        <h2 class="drawer-title">AI Analysis</h2>
        <button @click="close" class="close-button">
          <svg
            class="close-icon"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M6 18L18 6M6 6l12 12"
            />
          </svg>
        </button>
      </div>

      <div class="drawer-body">
        <div v-if="!fileId" class="no-file-message">
          <p>Please upload an Excel file first to start AI analysis.</p>
        </div>

        <div v-else class="chat-container">
          <!-- Conversation History -->
          <div class="messages-container" ref="messagesContainer">
            <div
              v-for="(message, index) in messages"
              :key="index"
              class="message"
              :class="message.role"
            >
              <div class="message-content">
                <div class="message-header">
                  <span class="message-role">{{
                    message.role === 'user' ? 'You' : 'AI'
                  }}</span>
                </div>
                <div class="message-text" v-html="formatMessage(message.text)"></div>
                <div
                  v-if="message.tokens"
                  class="message-meta"
                >
                  <span class="tokens-info">
                    Tokens: {{ message.tokens.total }}
                  </span>
                </div>
              </div>
            </div>

            <div v-if="analyzing" class="message assistant">
              <div class="message-content">
                <div class="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          </div>

          <!-- Prompt Input -->
          <div class="prompt-container">
            <div class="prompt-examples" v-if="messages.length === 0">
              <p class="examples-title">Try asking:</p>
              <button
                v-for="(example, index) in examplePrompts"
                :key="index"
                @click="useExample(example)"
                class="example-button"
              >
                {{ example }}
              </button>
            </div>

            <form @submit.prevent="sendPrompt" class="prompt-form">
              <textarea
                v-model="prompt"
                placeholder="Ask me anything about your data..."
                class="prompt-input"
                rows="3"
                :disabled="analyzing"
                @keydown.enter.exact.prevent="sendPrompt"
              ></textarea>
              <button
                type="submit"
                class="send-button"
                :disabled="!prompt.trim() || analyzing"
              >
                <svg
                  v-if="!analyzing"
                  class="send-icon"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"
                  />
                </svg>
                <div v-else class="button-spinner"></div>
              </button>
            </form>

            <div v-if="error" class="error-message">
              {{ error }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch, nextTick } from 'vue'
import { excelApi } from '../services/api'
import { marked } from 'marked'

export default {
  name: 'AiDrawer',
  props: {
    isOpen: {
      type: Boolean,
      default: false,
    },
    fileId: {
      type: String,
      default: null,
    },
    sheetName: {
      type: String,
      default: null,
    },
  },
  emits: ['close'],
  setup(props, { emit }) {
    const prompt = ref('')
    const messages = ref([])
    const analyzing = ref(false)
    const error = ref('')
    const messagesContainer = ref(null)

    const examplePrompts = [
      'What are the main trends in this data?',
      'Summarize the key statistics',
      'Are there any outliers or unusual values?',
      'What insights can you provide?',
    ]

    const close = () => {
      emit('close')
    }

    const formatMessage = (text) => {
      return marked(text)
    }

    const scrollToBottom = () => {
      nextTick(() => {
        if (messagesContainer.value) {
          messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
        }
      })
    }

    const sendPrompt = async () => {
      if (!prompt.value.trim() || analyzing.value || !props.fileId) return

      const userPrompt = prompt.value.trim()
      prompt.value = ''
      error.value = ''

      // Add user message
      messages.value.push({
        role: 'user',
        text: userPrompt,
      })

      scrollToBottom()
      analyzing.value = true

      try {
        const response = await excelApi.analyzeData(
          props.fileId,
          userPrompt,
          props.sheetName
        )

        // Add AI response
        messages.value.push({
          role: 'assistant',
          text: response.response,
          tokens: response.tokens_used,
          model: response.model,
        })

        scrollToBottom()
      } catch (err) {
        error.value = err.response?.data?.detail || 'Failed to analyze data'
        // Remove the user message if analysis failed
        messages.value.pop()
      } finally {
        analyzing.value = false
      }
    }

    const useExample = (example) => {
      prompt.value = example
      sendPrompt()
    }

    // Clear messages when file changes
    watch(
      () => props.fileId,
      () => {
        messages.value = []
        error.value = ''
      }
    )

    return {
      prompt,
      messages,
      analyzing,
      error,
      messagesContainer,
      examplePrompts,
      close,
      formatMessage,
      sendPrompt,
      useExample,
    }
  },
}
</script>

<style scoped>
.ai-drawer {
  position: fixed;
  top: 0;
  right: 0;
  bottom: 0;
  z-index: 1000;
  pointer-events: none;
}

.ai-drawer.open {
  pointer-events: auto;
}

.drawer-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.drawer-content {
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  width: 500px;
  max-width: 90vw;
  background: white;
  box-shadow: -4px 0 12px rgba(0, 0, 0, 0.15);
  display: flex;
  flex-direction: column;
  transform: translateX(100%);
  transition: transform 0.3s ease;
}

.ai-drawer.open .drawer-content {
  transform: translateX(0);
}

.drawer-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #e2e8f0;
  background-color: #f7fafc;
}

.drawer-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: #2d3748;
}

.close-button {
  background: none;
  border: none;
  cursor: pointer;
  padding: 0.5rem;
  color: #4a5568;
  transition: color 0.3s ease;
}

.close-button:hover {
  color: #2d3748;
}

.close-icon {
  width: 24px;
  height: 24px;
}

.drawer-body {
  flex: 1;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.no-file-message {
  padding: 2rem;
  text-align: center;
  color: #718096;
}

.chat-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.messages-container {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.message {
  display: flex;
  flex-direction: column;
}

.message.user .message-content {
  background-color: #4299e1;
  color: white;
  align-self: flex-end;
  max-width: 80%;
}

.message.assistant .message-content {
  background-color: #f7fafc;
  color: #2d3748;
  align-self: flex-start;
  max-width: 90%;
}

.message-content {
  padding: 1rem;
  border-radius: 12px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

.message-header {
  font-size: 0.75rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
  opacity: 0.8;
}

.message-text {
  font-size: 0.9rem;
  line-height: 1.6;
  word-wrap: break-word;
}

.message.assistant .message-text :deep(p) {
  margin-bottom: 0.5rem;
}

.message.assistant .message-text :deep(ul),
.message.assistant .message-text :deep(ol) {
  margin-left: 1.5rem;
  margin-bottom: 0.5rem;
}

.message.assistant .message-text :deep(code) {
  background-color: #2d3748;
  color: #e2e8f0;
  padding: 0.125rem 0.25rem;
  border-radius: 3px;
  font-size: 0.85em;
}

.message-meta {
  margin-top: 0.5rem;
  font-size: 0.7rem;
  opacity: 0.6;
}

.typing-indicator {
  display: flex;
  gap: 0.25rem;
  padding: 0.5rem;
}

.typing-indicator span {
  width: 8px;
  height: 8px;
  background-color: #4a5568;
  border-radius: 50%;
  animation: typing 1.4s infinite;
}

.typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {
  0%,
  60%,
  100% {
    opacity: 0.3;
    transform: translateY(0);
  }
  30% {
    opacity: 1;
    transform: translateY(-10px);
  }
}

.prompt-container {
  border-top: 1px solid #e2e8f0;
  padding: 1rem;
  background-color: white;
}

.prompt-examples {
  margin-bottom: 1rem;
}

.examples-title {
  font-size: 0.875rem;
  color: #4a5568;
  margin-bottom: 0.5rem;
}

.example-button {
  display: block;
  width: 100%;
  text-align: left;
  padding: 0.5rem 0.75rem;
  margin-bottom: 0.5rem;
  background-color: #f7fafc;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 0.875rem;
  color: #4a5568;
  cursor: pointer;
  transition: all 0.3s ease;
}

.example-button:hover {
  background-color: #edf2f7;
  border-color: #cbd5e0;
}

.prompt-form {
  display: flex;
  gap: 0.5rem;
}

.prompt-input {
  flex: 1;
  padding: 0.75rem;
  border: 1px solid #cbd5e0;
  border-radius: 8px;
  font-size: 0.875rem;
  resize: none;
  font-family: inherit;
}

.prompt-input:focus {
  outline: none;
  border-color: #4299e1;
  box-shadow: 0 0 0 3px rgba(66, 153, 225, 0.1);
}

.send-button {
  padding: 0.75rem 1rem;
  background-color: #4299e1;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

.send-button:hover:not(:disabled) {
  background-color: #3182ce;
}

.send-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.send-icon {
  width: 20px;
  height: 20px;
}

.button-spinner {
  width: 20px;
  height: 20px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

.error-message {
  margin-top: 0.5rem;
  padding: 0.75rem;
  background-color: #fff5f5;
  color: #c53030;
  border-radius: 6px;
  font-size: 0.875rem;
  border: 1px solid #feb2b2;
}
</style>
