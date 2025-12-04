import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import '../styles/ShopCategory.css';

function ShopCategory() {
  const { category } = useParams();
  const { user } = useAuth();
  const navigate = useNavigate();
  const [products, setProducts] = useState([]);
  const [sortBy, setSortBy] = useState('featured');
  const [currentPage, setCurrentPage] = useState(1);
  const [loading, setLoading] = useState(true);
  const [totalPages, setTotalPages] = useState(1);
  const productsPerPage = 12;

  useEffect(() => {
    fetchProducts();
  }, [category, sortBy, currentPage]);

  const fetchProducts = async () => {
    setLoading(true);
    try {
      let sortParam = '';
      switch (sortBy) {
        case 'price-low':
          sortParam = 'price_low';
          break;
        case 'price-high':
          sortParam = 'price_high';
          break;
        case 'rating':
          sortParam = 'rating';
          break;
        case 'newest':
          sortParam = 'newest';
          break;
        default:
          sortParam = 'newest';
      }

      const response = await fetch(
        `http://localhost:8000/api/products/?category=${category}&sort=${sortParam}&page=${currentPage}&_t=${Date.now()}`,
        {
          cache: 'no-store'
        }
      );
      const data = await response.json();
      
      setProducts(data.results || []);
      if (data.meta) {
        setTotalPages(data.meta.total_pages);
      }
    } catch (error) {
      console.error('Error fetching products:', error);
      setProducts([]);
    } finally {
      setLoading(false);
    }
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(price);
  };

  const handleProductClick = (productId) => {
    if (!user) {
      navigate('/login', { state: { from: `/product/${productId}` } });
    } else {
      navigate(`/product/${productId}`);
    }
  };

  const paginate = (pageNumber) => {
    setCurrentPage(pageNumber);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="shop-category">
      <div className="container">
        {/* Header */}
        <div className="shop-header">
          <div>
            <h1 className="shop-title">
              {category === 'women' ? "Women's Fashion" : 'Accessories'}
            </h1>
            <p className="shop-subtitle">
              {products.length} {products.length === 1 ? 'item' : 'items'}
            </p>
          </div>
          <div className="shop-controls">
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="sort-select"
            >
              <option value="featured">Featured</option>
              <option value="price-low">Price: Low to High</option>
              <option value="price-high">Price: High to Low</option>
              <option value="rating">Highest Rated</option>
            </select>
          </div>
        </div>

        {/* Products Grid */}
        {loading ? (
          <div className="loading-container">
            <div className="spinner"></div>
            <p>Loading products...</p>
          </div>
        ) : products.length === 0 ? (
          <div className="empty-state">
            <p>No products found in this category.</p>
          </div>
        ) : (
          <div className="products-grid">
            {products.map((product) => (
            <div
              key={product.id}
              className="product-card"
              onClick={() => handleProductClick(product.id)}
            >
              <div className="product-image">
                <img src={product.primary_image || product.images?.[0]} alt={product.title} />
                <span className={`stock-badge ${product.stock_status === 'low_stock' ? 'low' : ''}`}>
                  {product.stock_status === 'out_of_stock' ? 'Out of Stock' : product.stock_status === 'low_stock' ? 'Low Stock' : 'In Stock'}
                </span>
              </div>
              <div className="product-info">
                <h3 className="product-title">{product.title}</h3>
                <div className="product-rating">
                  {'⭐'.repeat(Math.floor(product.rating))}
                  <span className="rating-value">({product.rating})</span>
                </div>
                <p className="product-price">{formatPrice(product.price)}</p>
              </div>
            </div>
            ))}
          </div>
        )}

        {/* Pagination */}
        {totalPages > 1 && (
          <div className="pagination">
            <button
              className="pagination-btn"
              onClick={() => paginate(currentPage - 1)}
              disabled={currentPage === 1}
            >
              ← Previous
            </button>
            <div className="pagination-numbers">
              {[...Array(totalPages)].map((_, index) => (
                <button
                  key={index + 1}
                  className={`pagination-number ${currentPage === index + 1 ? 'active' : ''}`}
                  onClick={() => paginate(index + 1)}
                >
                  {index + 1}
                </button>
              ))}
            </div>
            <button
              className="pagination-btn"
              onClick={() => paginate(currentPage + 1)}
              disabled={currentPage === totalPages}
            >
              Next →
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export default ShopCategory;
