// Placeholder for file I/O utility functions
import fs from 'fs/promises';
import path from 'path';

const DATA_DIR = path.join(process.cwd(), 'data');

/**
 * Read JSON file
 * @param {string} category - 'boards' or 'users'
 * @param {string} filename - File name
 * @returns {Promise<Object>} Parsed JSON data
 */
export const readJSON = async (category, filename) => {
  try {
    const filePath = path.join(DATA_DIR, category, `${filename}.json`);
    const data = await fs.readFile(filePath, 'utf-8');
    return JSON.parse(data);
  } catch (error) {
    if (error.code === 'ENOENT') {
      return null; // File not found
    }
    throw error;
  }
};

/**
 * Write JSON file atomically
 * @param {string} category - 'boards' or 'users'
 * @param {string} filename - File name
 * @param {Object} data - Data to write
 */
export const writeJSON = async (category, filename, data) => {
  const filePath = path.join(DATA_DIR, category, `${filename}.json`);
  const tempPath = `${filePath}.tmp`;

  try {
    // Write to temp file first
    await fs.writeFile(tempPath, JSON.stringify(data, null, 2), 'utf-8');
    // Atomic rename
    await fs.rename(tempPath, filePath);
  } catch (error) {
    // Clean up temp file if it exists
    try {
      await fs.unlink(tempPath);
    } catch (e) {
      // Ignore cleanup errors
    }
    throw error;
  }
};

/**
 * Delete JSON file
 * @param {string} category - 'boards' or 'users'
 * @param {string} filename - File name
 */
export const deleteJSON = async (category, filename) => {
  const filePath = path.join(DATA_DIR, category, `${filename}.json`);
  await fs.unlink(filePath);
};

/**
 * List all files in a category
 * @param {string} category - 'boards' or 'users'
 * @returns {Promise<string[]>} Array of filenames (without .json extension)
 */
export const listFiles = async (category) => {
  try {
    const dirPath = path.join(DATA_DIR, category);
    const files = await fs.readdir(dirPath);
    return files
      .filter(file => file.endsWith('.json'))
      .map(file => file.replace('.json', ''));
  } catch (error) {
    if (error.code === 'ENOENT') {
      return [];
    }
    throw error;
  }
};
