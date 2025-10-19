// Placeholder for Board model
// This will contain board data structure and validation

export class Board {
  constructor(data) {
    this.id = data.id || this.generateId();
    this.name = data.name;
    this.description = data.description || '';
    this.ownerId = data.ownerId;
    this.members = data.members || [];
    this.columns = data.columns || ['To Do', 'In Progress', 'Done'];
    this.cards = data.cards || [];
    this.createdAt = data.createdAt || new Date().toISOString();
    this.updatedAt = data.updatedAt || new Date().toISOString();
    this.archived = data.archived || false;
  }

  generateId() {
    return `board_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
  }

  validate() {
    if (!this.name || this.name.trim().length === 0) {
      throw new Error('Board name is required');
    }
    if (!this.ownerId) {
      throw new Error('Board owner is required');
    }
    return true;
  }

  toJSON() {
    return {
      id: this.id,
      name: this.name,
      description: this.description,
      ownerId: this.ownerId,
      members: this.members,
      columns: this.columns,
      cards: this.cards,
      createdAt: this.createdAt,
      updatedAt: this.updatedAt,
      archived: this.archived
    };
  }
}
