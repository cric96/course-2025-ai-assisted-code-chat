// Placeholder for User model
// This will contain user data structure and validation

export class User {
  constructor(data) {
    this.id = data.id || this.generateId();
    this.email = data.email;
    this.displayName = data.displayName || '';
    this.avatarUrl = data.avatarUrl || '';
    this.passwordHash = data.passwordHash;
    this.createdAt = data.createdAt || new Date().toISOString();
    this.boards = data.boards || [];
  }

  generateId() {
    return `user_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
  }

  validate() {
    if (!this.email || !this.email.includes('@')) {
      throw new Error('Valid email is required');
    }
    if (!this.passwordHash) {
      throw new Error('Password is required');
    }
    return true;
  }

  toJSON() {
    return {
      id: this.id,
      email: this.email,
      displayName: this.displayName,
      avatarUrl: this.avatarUrl,
      createdAt: this.createdAt,
      boards: this.boards
    };
  }

  toSafeJSON() {
    const json = this.toJSON();
    delete json.passwordHash;
    return json;
  }
}
