Rails.application.routes.draw do
  resource :session, only: %i[ new create destroy ]

  resources :cards, only: %i[ index show ] do
    scope module: :cards do
      resource :pin, only: %i[ create destroy ]
      resource :move, only: :create
    end
  end

  resources :pins, only: :index

  resources :boards, only: [] do
    resources :memberships, only: :destroy, module: :boards
  end

  # Reveal health status on /up that returns 200 if the app boots with no exceptions, otherwise 500.
  get "up" => "rails/health#show", as: :rails_health_check

  root "cards#index"
end
