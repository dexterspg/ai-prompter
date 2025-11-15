<template>
  <div id="app" class="app">
    <header class="app-header">
      <div class="header-content">
        <h1 class="app-title">
          <svg
            class="title-icon"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"
            />
          </svg>
          AI Excel Analyzer
        </h1>
        <button
          v-if="fileData"
          @click="toggleDrawer"
          class="ai-button"
        >
          <svg
            class="ai-icon"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"
            />
          </svg>
          Ask AI
        </button>
      </div>
    </header>

    <main class="app-main">
      <div v-if="!fileData" class="upload-section">
        <FileUpload @file-uploaded="handleFileUploaded" />
      </div>
      <div v-else class="data-section">
        <div class="data-actions">
          <button @click="clearData" class="clear-button">
            <svg
              class="clear-icon"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
              />
            </svg>
            Clear Data
          </button>
        </div>
        <DataTable
          :fileData="fileData"
          @sheet-changed="handleSheetChanged"
        />
      </div>
    </main>

    <AiDrawer
      :isOpen="drawerOpen"
      :fileId="fileData?.file_id"
      :sheetName="selectedSheet"
      @close="drawerOpen = false"
    />
  </div>
</template>

<script>
import { ref } from 'vue'
import FileUpload from './components/FileUpload.vue'
import DataTable from './components/DataTable.vue'
import AiDrawer from './components/AiDrawer.vue'

export default {
  name: 'App',
  components: {
    FileUpload,
    DataTable,
    AiDrawer,
  },
  setup() {
    const fileData = ref(null)
    const drawerOpen = ref(false)
    const selectedSheet = ref(null)

    const handleFileUploaded = (data) => {
      fileData.value = data
      // Auto-open drawer after successful upload
      setTimeout(() => {
        drawerOpen.value = true
      }, 500)
    }

    const handleSheetChanged = (sheetName) => {
      selectedSheet.value = sheetName
    }

    const toggleDrawer = () => {
      drawerOpen.value = !drawerOpen.value
    }

    const clearData = () => {
      if (confirm('Are you sure you want to clear the current data?')) {
        fileData.value = null
        selectedSheet.value = null
        drawerOpen.value = false
      }
    }

    return {
      fileData,
      drawerOpen,
      selectedSheet,
      handleFileUploaded,
      handleSheetChanged,
      toggleDrawer,
      clearData,
    }
  },
}
</script>

<style scoped>
.app {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.app-header {
  background: white;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-content {
  max-width: 1400px;
  margin: 0 auto;
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.app-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: #2d3748;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.title-icon {
  width: 32px;
  height: 32px;
  color: #4299e1;
}

.ai-button {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.ai-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
}

.ai-icon {
  width: 20px;
  height: 20px;
}

.app-main {
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
}

.upload-section {
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.data-section {
  background: white;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.data-actions {
  padding: 1rem 2rem;
  background-color: #f7fafc;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  justify-content: flex-end;
}

.clear-button {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background-color: #fc8181;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.clear-button:hover {
  background-color: #f56565;
}

.clear-icon {
  width: 18px;
  height: 18px;
}
</style>
