
import { useEffect, useState } from 'react'
import './App.css'

<<<<<<< HEAD
const API_BASE_URL = (
  import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
).replace(/\/$/, '')
const API_URL = `${API_BASE_URL}/predict`
=======
const API_URL = 'https://dermacare-skin-api.onrender.com/predict'
>>>>>>> 9c90a65 (Update frontend API and backend CORS)

const skinConcerns = [
  'Redness',
  'Dark spots',
  'Dark circles',
  'Inflammatory acne',
  'Non-inflammatory acne',
  'Pigmentation',
  'Pores',
  'Wrinkles',
]

function App() {
  const [selectedImage, setSelectedImage] = useState(null)
  const [preview, setPreview] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    return () => {
      if (preview) {
        URL.revokeObjectURL(preview)
      }
    }
  }, [preview])

  const handleImageChange = (event) => {
    const file = event.target.files?.[0]

    if (!file) return

    const allowedTypes = [
      'image/jpeg',
      'image/png',
      'image/webp',
      'image/bmp',
    ]

    if (!allowedTypes.includes(file.type)) {
      setError('Please select a JPG, PNG, WEBP or BMP image.')
      return
    }

    if (file.size > 10 * 1024 * 1024) {
      setError('Image size must be 10 MB or smaller.')
      return
    }

    if (preview) {
      URL.revokeObjectURL(preview)
    }

    setSelectedImage(file)
    setPreview(URL.createObjectURL(file))
    setResult(null)
    setError('')
  }

  const analyzeSkin = async () => {
    if (!selectedImage) {
      setError('Please upload a facial image first.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const formData = new FormData()
      formData.append('image', selectedImage)

      const response = await fetch(API_URL, {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          data.detail || 'Unable to analyze the image.'
        )
      }

      setResult(data)

    } catch (err) {
      setError(
        err.message ||
        'Could not connect to the skincare API. Please check whether the backend is running.'
      )
    } finally {
      setLoading(false)
    }
  }

  const resetAnalysis = () => {
    if (preview) {
      URL.revokeObjectURL(preview)
    }

    setSelectedImage(null)
    setPreview('')
    setResult(null)
    setError('')

    const input = document.getElementById('skin-image')
    if (input) input.value = ''

    window.location.hash = 'analysis'
  }

  const formatConcern = (concern) => {
    if (!concern) return ''

    return concern
      .replace(/\b\w/g, (letter) => letter.toUpperCase())
  }

  const getIngredients = (product) => {
    if (!Array.isArray(product.matched_ingredients)) {
      return []
    }

    return product.matched_ingredients.filter(Boolean)
  }

  const getPrice = (product) => {
    if (
      product.price === null ||
      product.price === undefined ||
      !Number.isFinite(Number(product.price))
    ) {
      return null
    }

    return Number(product.price).toFixed(2)
  }

  return (
    <div className="app" id="home">

      <header className="header">
        <a className="brand" href="#home">
          <span className="brand-icon">✿</span>
          <span>
            Derma<span className="brand-accent">Care</span>
          </span>
        </a>

        <nav className="navigation">
          <a href="#home">Home</a>
          <a href="#analysis">Skin Analysis</a>
          <a href="#about">About</a>
        </nav>

        <a className="header-button" href="#analysis">
          Analyze Skin
        </a>
      </header>

      <main>

        <section className="hero" id="home">
          <div className="hero-content">
            <p className="eyebrow">
              PERSONALIZED SKINCARE DISCOVERY
            </p>

            <h1>
              Understand Your Skin.
              <br />
              Discover Better Skincare.
            </h1>

            <p>
              Upload a facial image to explore possible visible skin
              concerns using an AI-powered image classification model
              and discover skincare products matched through
              ingredient information.
            </p>

            <a className="primary-button" href="#analysis">
              Start Skin Analysis →
            </a>
          </div>

          <div className="hero-decoration">
            <span>✿</span>
          </div>
        </section>

        <section className="analysis-section" id="analysis">

          <div className="section-heading">
            <p className="eyebrow">YOUR SKIN JOURNEY</p>

            <h2>Discover Your Skin Concerns</h2>

            <p>
              Upload a clear facial image and let the trained model
              analyze visible skin patterns.
            </p>
          </div>

          <div className="analysis-card">

            <div className="upload-area">

              <div className="upload-icon">↑</div>

              <h3>Upload Your Facial Image</h3>

              <p>
                Choose a clear image in JPG, PNG, WEBP or BMP format.
              </p>

              <label
                htmlFor="skin-image"
                className="upload-button"
              >
                Choose Image
              </label>

              <input
                id="skin-image"
                type="file"
                accept="image/jpeg,image/png,image/webp,image/bmp"
                onChange={handleImageChange}
                hidden
              />

              {preview && (
                <div className="image-preview">
                  <img
                    src={preview}
                    alt="Selected facial image"
                  />

                  <p>
                    ✓ {selectedImage?.name}
                  </p>

                  <button
                    type="button"
                    className="change-image-button"
                    onClick={() => {
                      document.getElementById('skin-image').click()
                    }}
                  >
                    Choose another image
                  </button>
                </div>
              )}

              <p className="upload-note">
                Maximum image size: 10 MB
              </p>

            </div>

            <div className="concern-information">

              <h3>Skin Concerns Supported</h3>

              <p>
                Your image is processed by the trained MobileNetV2
                model to predict one of eight predefined categories.
              </p>

              <div className="concern-list">
                {skinConcerns.map((concern) => (
                  <span key={concern}>
                    • {concern}
                  </span>
                ))}
              </div>

              <div className="notice">
                <strong>Good to know</strong>
                <p>
                  This is an educational tool, not a medical
                  diagnosis. Use an image you have permission to upload.
                </p>
              </div>

            </div>

            <div className="analysis-actions">

              <button
                type="button"
                className="analyze-button"
                onClick={analyzeSkin}
                disabled={!selectedImage || loading}
              >
                {loading
                  ? 'Analyzing your image...'
                  : 'Analyze My Skin →'}
              </button>

              <button
                type="button"
                className="clear-button"
                onClick={resetAnalysis}
              >
                Clear and start again
              </button>

            </div>

            {error && (
              <div className="error-message" role="alert">
                {error}
              </div>
            )}

          </div>

        </section>

        {result && (
          <section className="results-section">

            <div className="section-heading">
              <p className="eyebrow">YOUR ANALYSIS RESULTS</p>

              <h2>Your Personalized Results</h2>

              <p>
                Based on the prediction from your trained model.
              </p>
            </div>

            <div className="prediction-card">

              <div>
                <p className="result-label">
                  PREDICTED SKIN CONCERN
                </p>

                <h3>
                  {formatConcern(result.predicted_concern)}
                </h3>

                <p>
                  Model confidence:{' '}
                  {(Number(result.confidence) * 100).toFixed(1)}%
                </p>
              </div>

              <span className="result-icon">✿</span>

            </div>

            <div className="products-section">

              <div className="section-heading">
                <p className="eyebrow">PRODUCT DISCOVERY</p>

                <h2>Products to Explore</h2>

                <p>
                  Products matched using ingredient keywords
                  associated with the predicted concern.
                </p>
              </div>

              {Array.isArray(result.recommended_products) &&
              result.recommended_products.length > 0 ? (

                <div className="products-grid">

                  {result.recommended_products.map(
                    (product, index) => {

                      const ingredientList = getIngredients(product)
                      const price = getPrice(product)

                      return (
                        <article
                          className="product-card"
                          key={`${product.product_name || 'product'}-${index}`}
                        >

                          <div className="product-icon">
                            ✧
                          </div>

                          <p className="product-type">
                            {product.product_type || 'Skincare'}
                          </p>

                          <h3 className="product-name">
                            {product.product_name || 'Unnamed product'}
                          </h3>

                          {price !== null && (
                            <p className="product-price">
                              {product.currency || 'INR'} {price}
                            </p>
                          )}

                          {ingredientList.length > 0 && (
                            <div className="ingredients">
                              <strong>Matching ingredients</strong>

                              <p>
                                {ingredientList.join(', ')}
                              </p>
                            </div>
                          )}

                          {Array.isArray(product.ingredient_details) &&
                            product.ingredient_details.length > 0 && (
                              <div className="ingredient-details">

                                <strong>Ingredient information</strong>

                                {product.ingredient_details.map(
                                  (detail, detailIndex) => (
                                    <div
                                      className="ingredient-detail"
                                      key={`${detail.ingredient || 'ingredient'}-${detailIndex}`}
                                    >

                                      <h4>
                                        {detail.ingredient || 'Ingredient'}
                                      </h4>

                                      <p>
                                        <strong>Function:</strong>{' '}
                                        {detail.function ?? 'Not available'}
                                      </p>

                                      <p>
                                        <strong>Active ingredient:</strong>{' '}
                                        {detail.is_active == null
                                          ? 'Not available'
                                          : Number(detail.is_active) === 1
                                            ? 'Yes'
                                            : 'No'}
                                      </p>

                                      <p>
                                        <strong>FA trigger flag:</strong>{' '}
                                        {detail.fa_trigger ?? 'Not available'}
                                      </p>

                                      <p>
                                        <strong>Comedogenic rating:</strong>{' '}
                                        {detail.comedogenic ?? 'Not available'}
                                      </p>

                                      <p>
                                        <strong>Fragrance flag:</strong>{' '}
                                        {detail.fragrance ?? 'Not available'}
                                      </p>

                                      <p>
                                        <strong>EU allergen flag:</strong>{' '}
                                        {detail.eu_allergen ?? 'Not available'}
                                      </p>

                                      <p>
                                        <strong>Alcohol type:</strong>{' '}
                                        {detail.alcohol_type ?? 'Not available'}
                                      </p>

                                      <p>
                                        <strong>Pregnancy caution flag:</strong>{' '}
                                        {detail.pregnancy_caution ?? 'Not available'}
                                      </p>

                                    </div>
                                  )
                                )}

                              </div>
                            )}

                          {product.product_url && (
                            <a
                              className="product-link"
                              href={product.product_url}
                              target="_blank"
                              rel="noopener noreferrer"
                            >
                              View product ↗
                            </a>
                          )}

                        </article>
                      )
                    }
                  )}

                </div>

              ) : (

                <div className="empty-products">
                  No matching products were returned. You can still
                  view your skin concern result.
                </div>

              )}

            </div>

            <p className="disclaimer">
              {result.disclaimer ||
                'These results are educational and do not replace advice from a qualified dermatologist. Ingredient matching does not guarantee product suitability or effectiveness.'}
            </p>

            <button
              type="button"
              className="reset-button"
              onClick={resetAnalysis}
            >
              Analyze another image
            </button>

          </section>
        )}

        <section className="about-section" id="about">
          <p className="eyebrow">ABOUT THE PROJECT</p>

          <h2>AI-Powered Skincare Research</h2>

          <p>
            This project combines deep learning-based facial image
            classification with ingredient-based skincare product
            matching. It is developed as an educational project
            exploring the application of artificial intelligence
            in personalized skincare discovery.
          </p>
        </section>

      </main>

      <footer className="footer">

        <a className="brand" href="#home">
          <span className="brand-icon">✿</span>
          <span>
            Derma<span className="brand-accent">Care</span>
          </span>
        </a>

        <p>AI-powered skincare research project</p>

        <span>
          Designed to help you explore skincare with more confidence.
        </span>

      </footer>

    </div>
  )
}

export default App
