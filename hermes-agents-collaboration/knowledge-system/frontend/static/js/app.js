// Hermes Knowledge System - JavaScript Application

class KnowledgeApp {
    constructor() {
        this.apiBase = '/api';
        this.currentItem = null;
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadStats();
        this.loadCategories();
        this.loadTags();
        this.loadBrowseData();
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const view = e.currentTarget.dataset.view;
                this.switchView(view);
            });
        });

        // Search
        document.getElementById('search-btn').addEventListener('click', () => this.performSearch());
        document.getElementById('search-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.performSearch();
        });

        // Filters
        document.getElementById('category-filter').addEventListener('change', () => this.performSearch());
        document.getElementById('tag-filter').addEventListener('change', () => this.performSearch());

        // Add Form
        document.getElementById('add-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.addKnowledge();
        });

        // Browse Controls
        document.getElementById('refresh-browse').addEventListener('click', () => this.loadBrowseData());
        document.getElementById('browse-category').addEventListener('change', () => this.loadBrowseData());
        document.getElementById('browse-tag').addEventListener('change', () => this.loadBrowseData());

        // Stats Actions
        document.getElementById('optimize-index').addEventListener('click', () => this.optimizeIndex());
        document.getElementById('sync-index').addEventListener('click', () => this.syncIndex());

        // Modals
        document.querySelectorAll('.close-modal').forEach(btn => {
            btn.addEventListener('click', () => this.closeModals());
        });

        document.getElementById('edit-item').addEventListener('click', () => this.openEditModal());
        document.getElementById('delete-item').addEventListener('click', () => this.deleteCurrentItem());
        document.getElementById('save-edit').addEventListener('click', () => this.saveEdit());

        // Close modals on outside click
        document.querySelectorAll('.modal').forEach(modal => {
            modal.addEventListener('click', (e) => {
                if (e.target === modal) this.closeModals();
            });
        });
    }

    switchView(viewName) {
        // Update navigation
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.view === viewName);
        });

        // Update views
        document.querySelectorAll('.view').forEach(view => {
            view.classList.toggle('active', view.id === `${viewName}-view`);
        });

        // Load data for specific views
        if (viewName === 'browse') {
            this.loadBrowseData();
        } else if (viewName === 'stats') {
            this.loadStats();
        }
    }

    async loadStats() {
        try {
            const response = await fetch(`${this.apiBase}/stats`);
            const data = await response.json();

            if (data.success) {
                const stats = data.data;
                document.getElementById('total-items').textContent = stats.total_items || 0;
                document.getElementById('total-categories').textContent = stats.categories || 0;
                document.getElementById('total-tags').textContent = stats.tags || 0;

                // Stats view
                document.getElementById('stat-total').textContent = stats.total_items || 0;
                document.getElementById('stat-categories').textContent = stats.categories || 0;
                document.getElementById('stat-tags').textContent = stats.tags || 0;
                document.getElementById('stat-authors').textContent = stats.authors || 0;

                // Index details
                if (stats.index_size) {
                    const sizeKB = (stats.index_size / 1024).toFixed(2);
                    document.getElementById('index-size').textContent = `${sizeKB} KB`;
                }
                if (stats.last_updated) {
                    const date = new Date(stats.last_updated);
                    document.getElementById('last-updated').textContent = date.toLocaleString('fr-FR');
                }
            }
        } catch (error) {
            console.error('Error loading stats:', error);
        }
    }

    async loadCategories() {
        try {
            const response = await fetch(`${this.apiBase}/categories`);
            const data = await response.json();

            if (data.success) {
                const categories = data.data;

                // Update search filter
                const searchFilter = document.getElementById('category-filter');
                searchFilter.innerHTML = '<option value="">Toutes les catégories</option>';
                categories.forEach(cat => {
                    searchFilter.innerHTML += `<option value="${cat}">${cat}</option>`;
                });

                // Update browse filter
                const browseFilter = document.getElementById('browse-category');
                browseFilter.innerHTML = '<option value="">Toutes les catégories</option>';
                categories.forEach(cat => {
                    browseFilter.innerHTML += `<option value="${cat}">${cat}</option>`;
                });

                // Update add form suggestions
                const suggestions = document.getElementById('category-suggestions');
                suggestions.innerHTML = '';
                categories.forEach(cat => {
                    suggestions.innerHTML += `<option value="${cat}">`;
                });
            }
        } catch (error) {
            console.error('Error loading categories:', error);
        }
    }

    async loadTags() {
        try {
            const response = await fetch(`${this.apiBase}/tags`);
            const data = await response.json();

            if (data.success) {
                const tags = data.data;

                // Update search filter
                const searchFilter = document.getElementById('tag-filter');
                searchFilter.innerHTML = '<option value="">Tous les tags</option>';
                tags.forEach(tag => {
                    searchFilter.innerHTML += `<option value="${tag}">${tag}</option>`;
                });

                // Update browse filter
                const browseFilter = document.getElementById('browse-tag');
                browseFilter.innerHTML = '<option value="">Tous les tags</option>';
                tags.forEach(tag => {
                    browseFilter.innerHTML += `<option value="${tag}">${tag}</option>`;
                });
            }
        } catch (error) {
            console.error('Error loading tags:', error);
        }
    }

    async performSearch() {
        const query = document.getElementById('search-input').value.trim();
        const category = document.getElementById('category-filter').value;
        const tag = document.getElementById('tag-filter').value;

        if (!query) {
            this.showToast('Veuillez entrer une recherche', 'warning');
            return;
        }

        try {
            let url = `${this.apiBase}/search?q=${encodeURIComponent(query)}`;
            if (category) url += `&category=${encodeURIComponent(category)}`;
            if (tag) url += `&tag=${encodeURIComponent(tag)}`;

            const response = await fetch(url);
            const data = await response.json();

            if (data.success) {
                this.displayResults(data.data, 'search-results');
            } else {
                this.showToast('Erreur lors de la recherche', 'error');
            }
        } catch (error) {
            console.error('Error searching:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    async loadBrowseData() {
        const category = document.getElementById('browse-category').value;
        const tag = document.getElementById('browse-tag').value;

        try {
            let url = `${this.apiBase}/knowledge`;
            if (category) url += `?category=${encodeURIComponent(category)}`;
            else if (tag) url += `?tag=${encodeURIComponent(tag)}`;

            const response = await fetch(url);
            const data = await response.json();

            if (data.success) {
                this.displayResults(data.data, 'browse-results');
            } else {
                this.showToast('Erreur lors du chargement', 'error');
            }
        } catch (error) {
            console.error('Error loading browse data:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    displayResults(items, containerId) {
        const container = document.getElementById(containerId);

        if (!items || items.length === 0) {
            container.innerHTML = `
                <div class="empty-state">
                    <i class="fas fa-search"></i>
                    <p>Aucun résultat trouvé</p>
                </div>
            `;
            return;
        }

        container.innerHTML = items.map(item => `
            <div class="knowledge-item" data-id="${item.id}">
                <div class="item-header">
                    <div>
                        <h3 class="item-title">${this.escapeHtml(item.title)}</h3>
                        <div class="item-meta">
                            <span class="meta-item">
                                <i class="fas fa-folder"></i>
                                ${this.escapeHtml(item.category)}
                            </span>
                            <span class="meta-item">
                                <i class="fas fa-user"></i>
                                ${this.escapeHtml(item.author)}
                            </span>
                            <span class="meta-item">
                                <i class="fas fa-calendar"></i>
                                ${this.formatDate(item.created_at)}
                            </span>
                        </div>
                    </div>
                    ${item.score ? `<span class="item-score">${item.score.toFixed(2)}</span>` : ''}
                </div>
                <div class="item-tags">
                    ${item.tags.map(tag => `<span class="tag">${this.escapeHtml(tag)}</span>`).join('')}
                </div>
                <div class="item-content">
                    ${this.escapeHtml(item.content.substring(0, 200))}${item.content.length > 200 ? '...' : ''}
                </div>
            </div>
        `).join('');

        // Add click listeners
        container.querySelectorAll('.knowledge-item').forEach(item => {
            item.addEventListener('click', () => {
                const itemId = item.dataset.id;
                this.showItemDetail(itemId);
            });
        });
    }

    async showItemDetail(itemId) {
        try {
            const response = await fetch(`${this.apiBase}/knowledge?id=${itemId}`);
            const data = await response.json();

            if (data.success) {
                this.currentItem = data.data;
                this.displayItemModal(data.data);
            } else {
                this.showToast('Erreur lors du chargement', 'error');
            }
        } catch (error) {
            console.error('Error loading item:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    displayItemModal(item) {
        document.getElementById('modal-title').textContent = item.title;
        document.getElementById('modal-category').textContent = item.category;
        document.getElementById('modal-author').textContent = item.author;
        document.getElementById('modal-date').textContent = this.formatDate(item.created_at);
        document.getElementById('modal-content').textContent = item.content;

        const tagsContainer = document.getElementById('modal-tags');
        tagsContainer.innerHTML = item.tags.map(tag =>
            `<span class="tag">${this.escapeHtml(tag)}</span>`
        ).join('');

        document.getElementById('item-modal').classList.add('active');
    }

    openEditModal() {
        if (!this.currentItem) return;

        document.getElementById('edit-id').value = this.currentItem.id;
        document.getElementById('edit-title').value = this.currentItem.title;
        document.getElementById('edit-category').value = this.currentItem.category;
        document.getElementById('edit-tags').value = this.currentItem.tags.join(', ');
        document.getElementById('edit-content').value = this.currentItem.content;

        document.getElementById('edit-modal').classList.add('active');
    }

    async saveEdit() {
        if (!this.currentItem) return;

        const itemId = document.getElementById('edit-id').value;
        const title = document.getElementById('edit-title').value.trim();
        const category = document.getElementById('edit-category').value.trim();
        const tags = document.getElementById('edit-tags').value.split(',').map(t => t.trim()).filter(t => t);
        const content = document.getElementById('edit-content').value.trim();

        if (!title || !category || !content) {
            this.showToast('Veuillez remplir tous les champs obligatoires', 'warning');
            return;
        }

        try {
            const response = await fetch(`${this.apiBase}/knowledge/${itemId}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    title,
                    category,
                    tags,
                    content
                })
            });

            const data = await response.json();

            if (data.success) {
                this.showToast('Connaissance mise à jour avec succès', 'success');
                this.closeModals();
                this.loadStats();
                this.loadBrowseData();
            } else {
                this.showToast('Erreur lors de la mise à jour', 'error');
            }
        } catch (error) {
            console.error('Error updating item:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    async deleteCurrentItem() {
        if (!this.currentItem) return;

        if (!confirm('Êtes-vous sûr de vouloir supprimer cette connaissance ?')) {
            return;
        }

        try {
            const response = await fetch(`${this.apiBase}/knowledge/${this.currentItem.id}`, {
                method: 'DELETE'
            });

            const data = await response.json();

            if (data.success) {
                this.showToast('Connaissance supprimée avec succès', 'success');
                this.closeModals();
                this.loadStats();
                this.loadBrowseData();
            } else {
                this.showToast('Erreur lors de la suppression', 'error');
            }
        } catch (error) {
            console.error('Error deleting item:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    async addKnowledge() {
        const title = document.getElementById('title').value.trim();
        const category = document.getElementById('category').value.trim();
        const tags = document.getElementById('tags').value.split(',').map(t => t.trim()).filter(t => t);
        const author = document.getElementById('author').value.trim();
        const content = document.getElementById('content').value.trim();

        if (!title || !category || !author || !content) {
            this.showToast('Veuillez remplir tous les champs obligatoires', 'warning');
            return;
        }

        try {
            const response = await fetch(`${this.apiBase}/knowledge`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    title,
                    category,
                    tags,
                    author,
                    content,
                    source: 'web'
                })
            });

            const data = await response.json();

            if (data.success) {
                this.showToast('Connaissance ajoutée avec succès', 'success');
                document.getElementById('add-form').reset();
                this.loadStats();
                this.loadCategories();
                this.loadTags();
            } else {
                this.showToast('Erreur lors de l\'ajout', 'error');
            }
        } catch (error) {
            console.error('Error adding knowledge:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    async optimizeIndex() {
        try {
            const response = await fetch(`${this.apiBase}/index/optimize`, {
                method: 'POST'
            });

            const data = await response.json();

            if (data.success) {
                this.showToast('Index optimisé avec succès', 'success');
                this.loadStats();
            } else {
                this.showToast('Erreur lors de l\'optimisation', 'error');
            }
        } catch (error) {
            console.error('Error optimizing index:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    async syncIndex() {
        try {
            const response = await fetch(`${this.apiBase}/index/sync`, {
                method: 'POST'
            });

            const data = await response.json();

            if (data.success) {
                this.showToast('Index synchronisé avec succès', 'success');
                this.loadStats();
            } else {
                this.showToast('Erreur lors de la synchronisation', 'error');
            }
        } catch (error) {
            console.error('Error syncing index:', error);
            this.showToast('Erreur de connexion', 'error');
        }
    }

    closeModals() {
        document.querySelectorAll('.modal').forEach(modal => {
            modal.classList.remove('active');
        });
    }

    showToast(message, type = 'info') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;

        const icons = {
            success: 'fas fa-check-circle',
            error: 'fas fa-exclamation-circle',
            warning: 'fas fa-exclamation-triangle',
            info: 'fas fa-info-circle'
        };

        toast.innerHTML = `<i class="${icons[type]}"></i> ${message}`;
        container.appendChild(toast);

        setTimeout(() => {
            toast.style.animation = 'slideIn 0.3s ease reverse';
            setTimeout(() => toast.remove(), 300);
        }, 3000);
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    formatDate(dateString) {
        if (!dateString) return '-';
        const date = new Date(dateString);
        return date.toLocaleString('fr-FR', {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
    }
}

// Initialize the app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.knowledgeApp = new KnowledgeApp();
});