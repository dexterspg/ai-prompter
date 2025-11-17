import axios from 'axios'

// Use relative URLs to leverage Vite's proxy
const API_BASE_URL = '/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const excelApi = {
  /**
   * Upload Excel file
   * @param {File} file - Excel file to upload
   * @returns {Promise} Response with file data
   */
  async uploadFile(file) {
    const formData = new FormData()
    formData.append('file', file)

    const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    return response.data
  },

  /**
   * Analyze data with AI
   * @param {string} fileId - File ID
   * @param {string} prompt - User prompt
   * @param {string} sheetName - Optional sheet name
   * @returns {Promise} AI analysis response
   */
  async analyzeData(fileId, prompt, sheetName = null) {
    const response = await api.post('/analyze', {
      file_id: fileId,
      prompt,
      sheet_name: sheetName,
    })
    return response.data
  },

  /**
   * Get file data
   * @param {string} fileId - File ID
   * @returns {Promise} File data
   */
  async getFileData(fileId) {
    const response = await api.get(`/data/${fileId}`)
    return response.data
  },

  /**
   * Delete file
   * @param {string} fileId - File ID
   * @returns {Promise} Deletion confirmation
   */
  async deleteFile(fileId) {
    const response = await api.delete(`/data/${fileId}`)
    return response.data
  },
}

export default api
