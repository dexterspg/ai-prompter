<template>
  <div class="data-table">
    <div v-if="fileData" class="table-container">
      <div class="table-header">
        <h2 class="table-title">{{ fileData.filename }}</h2>
        <div class="sheet-selector" v-if="sheetNames.length > 1">
          <label for="sheet-select">Sheet:</label>
          <select
            id="sheet-select"
            v-model="selectedSheet"
            class="sheet-select"
          >
            <option v-for="sheet in sheetNames" :key="sheet" :value="sheet">
              {{ sheet }}
            </option>
          </select>
        </div>
      </div>

      <div class="table-info">
        <span class="info-badge">
          {{ currentSheetData.shape.rows }} rows
        </span>
        <span class="info-badge">
          {{ currentSheetData.shape.columns }} columns
        </span>
      </div>

      <div class="table-wrapper">
        <table class="excel-table">
          <thead>
            <tr>
              <th
                v-for="column in currentSheetData.columns"
                :key="column"
                class="table-th"
              >
                {{ column }}
              </th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="(row, index) in displayedRows"
              :key="index"
              class="table-tr"
            >
              <td
                v-for="column in currentSheetData.columns"
                :key="column"
                class="table-td"
              >
                {{ formatCellValue(row[column]) }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div v-if="currentSheetData.data.length > maxRows" class="table-footer">
        <p class="footer-text">
          Showing first {{ maxRows }} of {{ currentSheetData.shape.rows }} rows
        </p>
      </div>
    </div>

    <div v-else class="empty-state">
      <p>No data loaded. Please upload an Excel file.</p>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch } from 'vue'

export default {
  name: 'DataTable',
  props: {
    fileData: {
      type: Object,
      default: null,
    },
  },
  emits: ['sheet-changed'],
  setup(props, { emit }) {
    const selectedSheet = ref('')
    const maxRows = ref(100)

    const sheetNames = computed(() => {
      return props.fileData?.data?.sheet_names || []
    })

    const currentSheetData = computed(() => {
      if (!props.fileData || !selectedSheet.value) return null
      return props.fileData.data.sheets[selectedSheet.value]
    })

    const displayedRows = computed(() => {
      if (!currentSheetData.value) return []
      return currentSheetData.value.data.slice(0, maxRows.value)
    })

    const formatCellValue = (value) => {
      if (value === null || value === undefined) return ''
      if (typeof value === 'number') {
        return value.toLocaleString()
      }
      return value
    }

    // Initialize selected sheet when data changes
    watch(
      () => props.fileData,
      (newData) => {
        if (newData && newData.data.sheet_names.length > 0) {
          selectedSheet.value = newData.data.sheet_names[0]
        }
      },
      { immediate: true }
    )

    // Emit sheet change
    watch(selectedSheet, (newSheet) => {
      emit('sheet-changed', newSheet)
    })

    return {
      selectedSheet,
      maxRows,
      sheetNames,
      currentSheetData,
      displayedRows,
      formatCellValue,
    }
  },
}
</script>

<style scoped>
.data-table {
  padding: 2rem;
  max-width: 100%;
}

.table-container {
  background: white;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  background-color: #f7fafc;
  border-bottom: 1px solid #e2e8f0;
}

.table-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: #2d3748;
}

.sheet-selector {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.sheet-selector label {
  font-size: 0.875rem;
  color: #4a5568;
}

.sheet-select {
  padding: 0.5rem 1rem;
  border: 1px solid #cbd5e0;
  border-radius: 6px;
  font-size: 0.875rem;
  background-color: white;
  cursor: pointer;
}

.table-info {
  display: flex;
  gap: 1rem;
  padding: 1rem 1.5rem;
  background-color: #f7fafc;
}

.info-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  background-color: #4299e1;
  color: white;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 500;
}

.table-wrapper {
  overflow-x: auto;
  max-height: 600px;
  overflow-y: auto;
}

.excel-table {
  width: 100%;
  border-collapse: collapse;
}

.table-th {
  background-color: #2d3748;
  color: white;
  padding: 0.75rem 1rem;
  text-align: left;
  font-weight: 600;
  font-size: 0.875rem;
  position: sticky;
  top: 0;
  z-index: 10;
}

.table-tr:nth-child(even) {
  background-color: #f7fafc;
}

.table-tr:hover {
  background-color: #edf2f7;
}

.table-td {
  padding: 0.75rem 1rem;
  border-bottom: 1px solid #e2e8f0;
  font-size: 0.875rem;
  color: #2d3748;
}

.table-footer {
  padding: 1rem 1.5rem;
  background-color: #f7fafc;
  border-top: 1px solid #e2e8f0;
}

.footer-text {
  font-size: 0.875rem;
  color: #718096;
  text-align: center;
}

.empty-state {
  text-align: center;
  padding: 3rem;
  color: #718096;
}
</style>
