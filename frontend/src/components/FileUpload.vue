<template>
  <div class="file-upload">
    <div class="upload-container">
      <div
        class="upload-zone"
        :class="{ 'drag-over': isDragOver }"
        @drop.prevent="handleDrop"
        @dragover.prevent="isDragOver = true"
        @dragleave.prevent="isDragOver = false"
      >
        <div v-if="!uploading" class="upload-content">
          <svg
            class="upload-icon"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
            />
          </svg>
          <h3 class="upload-title">Upload Excel File</h3>
          <p class="upload-description">Drag and drop or click to select</p>
          <input
            ref="fileInput"
            type="file"
            accept=".xlsx,.xls"
            @change="handleFileSelect"
            class="file-input"
          />
          <button @click="$refs.fileInput.click()" class="upload-button">
            Choose File
          </button>
        </div>
        <div v-else class="uploading">
          <div class="spinner"></div>
          <p>Uploading and processing...</p>
        </div>
      </div>
      <div v-if="error" class="error-message">
        {{ error }}
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { excelApi } from '../services/api'

export default {
  name: 'FileUpload',
  emits: ['file-uploaded'],
  setup(props, { emit }) {
    const isDragOver = ref(false)
    const uploading = ref(false)
    const error = ref('')
    const fileInput = ref(null)

    const handleFileSelect = async (event) => {
      const file = event.target.files[0]
      if (file) {
        await uploadFile(file)
      }
    }

    const handleDrop = async (event) => {
      isDragOver.value = false
      const file = event.dataTransfer.files[0]
      if (file) {
        await uploadFile(file)
      }
    }

    const uploadFile = async (file) => {
      if (!file.name.match(/\.(xlsx|xls)$/)) {
        error.value = 'Please upload an Excel file (.xlsx or .xls)'
        return
      }

      error.value = ''
      uploading.value = true

      try {
        console.log('Uploading file:', file.name)
        const response = await excelApi.uploadFile(file)
        console.log('Upload successful:', response)
        emit('file-uploaded', response)
      } catch (err) {
        console.error('Upload error:', err)
        const errorMsg = err.response?.data?.detail || err.message || 'Failed to upload file'
        error.value = errorMsg + ' - Make sure the backend is running on port 8000'
      } finally {
        uploading.value = false
        if (fileInput.value) {
          fileInput.value.value = ''
        }
      }
    }

    return {
      isDragOver,
      uploading,
      error,
      fileInput,
      handleFileSelect,
      handleDrop,
    }
  },
}
</script>

<style scoped>
.file-upload {
  padding: 2rem;
}

.upload-container {
  max-width: 600px;
  margin: 0 auto;
}

.upload-zone {
  border: 2px dashed #cbd5e0;
  border-radius: 12px;
  padding: 3rem 2rem;
  text-align: center;
  transition: all 0.3s ease;
  background-color: #f7fafc;
  cursor: pointer;
}

.upload-zone:hover {
  border-color: #4299e1;
  background-color: #ebf8ff;
}

.upload-zone.drag-over {
  border-color: #4299e1;
  background-color: #ebf8ff;
  transform: scale(1.02);
}

.upload-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.upload-icon {
  width: 64px;
  height: 64px;
  color: #4299e1;
}

.upload-title {
  font-size: 1.5rem;
  font-weight: 600;
  color: #2d3748;
}

.upload-description {
  color: #718096;
  margin-bottom: 1rem;
}

.file-input {
  display: none;
}

.upload-button {
  background-color: #4299e1;
  color: white;
  padding: 0.75rem 2rem;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.upload-button:hover {
  background-color: #3182ce;
}

.uploading {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.spinner {
  width: 48px;
  height: 48px;
  border: 4px solid #e2e8f0;
  border-top-color: #4299e1;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.error-message {
  margin-top: 1rem;
  padding: 1rem;
  background-color: #fff5f5;
  color: #c53030;
  border-radius: 8px;
  border: 1px solid #feb2b2;
}
</style>
