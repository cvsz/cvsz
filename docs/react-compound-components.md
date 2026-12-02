# React Compound Components — In-Depth Notes

> Captured from technical discussion on advanced React component patterns.
> Focus: Compound Components pattern and related advanced techniques.

---

## 1. Overview of Advanced React Component Patterns

Advanced React component patterns enable greater flexibility, reusability, composition, and control over component behavior while reducing prop drilling and tight coupling. Modern React (React 18+) favors composition, custom hooks, and explicit APIs over older techniques such as Higher-Order Components.

Key patterns discussed:

1. **Compound Components**
2. Render Props / Children as Function
3. Prop Getters and Prop Collections
4. Control Props (Controlled + Uncontrolled Hybrid)
5. State Reducer Pattern
6. Polymorphic Components (`as` prop)
7. Custom Hooks + Composition (preferred modern approach)
8. Higher-Order Components (use sparingly)

**Recommended hierarchy for new code:**
1. Extract logic into custom hooks.
2. Use compound components for related UI pieces that share implicit state.
3. Apply prop getters / control props for highly interactive, accessible primitives.
4. Use the `as` prop for polymorphic rendering.
5. Fall back to render props only when the consumer must fully control the rendered output structure.
6. Avoid new HOCs unless integrating with a legacy API.

---

## 2. Compound Components — Core Concept

A compound component consists of a **parent** that manages shared state or behavior, and one or more **child** components that consume that shared state. The children are declared as direct (or nested) descendants of the parent. The parent does not receive the children through a rigid prop such as `items` or `renderItem`; the consumer composes the UI by nesting the child components.

This mirrors native HTML element relationships:

```html
<select>
  <option value="1">One</option>
  <option value="2">Two</option>
</select>
```

### Why This Pattern Is Powerful

- **Flexible Composition**: The consumer decides order, nesting, and conditional rendering.
- **Implicit State Sharing**: Children receive state and actions through context without explicit prop drilling.
- **Separation of Concerns**: Parent owns state and logic; children focus on rendering and accessibility.
- **Discoverable API**: Static properties (`Tabs.List`, `Tabs.Trigger`) create a clean, autocomplete-friendly surface.

---

## 3. Canonical Implementation

```tsx
import React, {
  createContext,
  useContext,
  useState,
  useCallback,
  ReactNode,
} from "react";

/* -------------------------------------------------------------------------- */
/* Context                                                                    */
/* -------------------------------------------------------------------------- */

interface TabsContextValue {
  activeValue: string;
  setActiveValue: (value: string) => void;
  registerTab: (value: string) => void;
  unregisterTab: (value: string) => void;
}

const TabsContext = createContext<TabsContextValue | null>(null);

function useTabs() {
  const ctx = useContext(TabsContext);
  if (!ctx) {
    throw new Error(
      "Tabs compound components must be rendered inside a <Tabs> provider"
    );
  }
  return ctx;
}

/* -------------------------------------------------------------------------- */
/* Parent                                                                     */
/* -------------------------------------------------------------------------- */

interface TabsProps {
  children: ReactNode;
  defaultValue?: string;
  value?: string;                    // controlled
  onValueChange?: (value: string) => void;
  orientation?: "horizontal" | "vertical";
}

function Tabs({
  children,
  defaultValue = "",
  value,
  onValueChange,
  orientation = "horizontal",
}: TabsProps) {
  const [internalValue, setInternalValue] = useState(defaultValue);
  const isControlled = value !== undefined;
  const activeValue = isControlled ? value : internalValue;

  const setActiveValue = useCallback(
    (next: string) => {
      if (!isControlled) {
        setInternalValue(next);
      }
      onValueChange?.(next);
    },
    [isControlled, onValueChange]
  );

  const registeredTabs = React.useRef(new Set<string>());

  const registerTab = useCallback((val: string) => {
    registeredTabs.current.add(val);
  }, []);

  const unregisterTab = useCallback((val: string) => {
    registeredTabs.current.delete(val);
  }, []);

  const contextValue: TabsContextValue = {
    activeValue,
    setActiveValue,
    registerTab,
    unregisterTab,
  };

  return (
    <TabsContext.Provider value={contextValue}>
      <div data-orientation={orientation}>{children}</div>
    </TabsContext.Provider>
  );
}

/* -------------------------------------------------------------------------- */
/* Children                                                                   */
/* -------------------------------------------------------------------------- */

function TabsList({ children, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div role="tablist" {...props}>
      {children}
    </div>
  );
}

interface TabsTriggerProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  value: string;
}

function TabsTrigger({ value, children, ...props }: TabsTriggerProps) {
  const { activeValue, setActiveValue, registerTab, unregisterTab } = useTabs();

  React.useEffect(() => {
    registerTab(value);
    return () => unregisterTab(value);
  }, [value, registerTab, unregisterTab]);

  const isSelected = activeValue === value;

  return (
    <button
      role="tab"
      type="button"
      aria-selected={isSelected}
      data-state={isSelected ? "active" : "inactive"}
      tabIndex={isSelected ? 0 : -1}
      onClick={() => setActiveValue(value)}
      {...props}
    >
      {children}
    </button>
  );
}

interface TabsContentProps extends React.HTMLAttributes<HTMLDivElement> {
  value: string;
  forceMount?: boolean;
}

function TabsContent({ value, forceMount = false, children, ...props }: TabsContentProps) {
  const { activeValue } = useTabs();
  const isSelected = activeValue === value;

  if (!forceMount && !isSelected) {
    return null;
  }

  return (
    <div
      role="tabpanel"
      data-state={isSelected ? "active" : "inactive"}
      hidden={!isSelected}
      {...props}
    >
      {children}
    </div>
  );
}

/* -------------------------------------------------------------------------- */
/* Static attachment (clean API)                                              */
/* -------------------------------------------------------------------------- */

Tabs.List = TabsList;
Tabs.Trigger = TabsTrigger;
Tabs.Content = TabsContent;

export { Tabs };
```

**Usage example:**

```tsx
<Tabs defaultValue="account">
  <Tabs.List>
    <Tabs.Trigger value="account">Account</Tabs.Trigger>
    <Tabs.Trigger value="password">Password</Tabs.Trigger>
  </Tabs.List>
  <Tabs.Content value="account">Account settings...</Tabs.Content>
  <Tabs.Content value="password">Password form...</Tabs.Content>
</Tabs>
```

---

## 4. Controlled vs Uncontrolled Modes

A production-grade compound component should support both modes:

- **Uncontrolled**: Parent manages its own state via `defaultValue`.
- **Controlled**: Parent receives `value` + `onValueChange` and becomes a pure reflection of external state.

Decision is made by checking whether the `value` prop is `undefined`. This matches the behavior of native form elements.

---

## 5. Advanced Capabilities

- **Registration of children**: Children can register/unregister themselves (useful for keyboard navigation and roving tabindex).
- **Force mounting**: Content panels can remain in the DOM when inactive (`forceMount`) to support animations or expensive subtrees.
- **Orientation & keyboard support**: Parent can expose orientation and implement arrow-key navigation.
- **Polymorphic triggers**: Support an `asChild` prop so consumers can render custom elements while still receiving correct handlers and ARIA attributes.
- **Composition flexibility**: Because the pattern relies on context (not `React.Children.map` + `cloneElement`), consumers may place the list after content, conditionally render triggers, wrap triggers, or nest compound components.

---

## 6. TypeScript Considerations

```tsx
interface TabsComponent extends React.FC<TabsProps> {
  List: typeof TabsList;
  Trigger: typeof TabsTrigger;
  Content: typeof TabsContent;
}

const Tabs = TabsRoot as TabsComponent;
Tabs.List = TabsList;
Tabs.Trigger = TabsTrigger;
Tabs.Content = TabsContent;
```

Generic versions become necessary for polymorphic components that must preserve the underlying element’s props.

---

## 7. Performance Characteristics

- Context updates cause all consumers of that context to re-render. High-frequency state can become expensive.
- Mitigations:
  - Split context into smaller contexts (state vs. actions).
  - Memoize the context value with `useMemo`.
  - Use `React.memo` on child components when appropriate.
  - Prefer local state + prop getters for extremely performance-sensitive cases.

---

## 8. Testing Strategies

- Test the public composition API rather than internal context values.
- Use `@testing-library/react` to render the full compound structure.
- Verify accessibility attributes (`role`, `aria-selected`, `tabIndex`).
- Test both controlled and uncontrolled modes.
- Assert that using a child outside the parent throws a clear error.

---

## 9. Common Pitfalls and Solutions

| Pitfall | Solution |
|---------|----------|
| Child used outside parent | Throw a descriptive error inside the custom hook |
| Missing controlled mode | Always support both controlled and uncontrolled |
| Context value identity changes every render | Memoize the context value |
| Overly rigid structure | Avoid `React.Children` mapping; rely on context |
| Accessibility gaps | Follow the corresponding WAI-ARIA Authoring Practices |
| Poor TypeScript DX | Explicitly type the compound component and static members |

---

## 10. Comparison with Alternative Patterns

- **Render Props / Function-as-Child**: Maximum rendering flexibility at the cost of verbosity.
- **Custom Hooks only**: Excellent for logic reuse but provides no declarative UI surface.
- **Single monolithic component**: Simpler for trivial cases; becomes unmaintainable as complexity grows.
- **Headless + styled wrappers**: Modern evolution of compound components (Radix UI, React Aria, Ariakit, Headless UI).

---

## 11. When to Prefer Compound Components

Use the pattern when:

- Multiple related pieces of UI must share state.
- The consumer needs control over structure and styling.
- Accessibility and keyboard behavior are non-trivial.
- You are building a design-system primitive (Tabs, Accordion, Menu, Dialog, Select, etc.).

Avoid it when the relationship is simple enough that ordinary props suffice, or when the state is highly dynamic and performance is critical.

---

## 12. Real-World Examples

- **Radix UI** — Tabs, Accordion, Dialog, DropdownMenu, Select
- **Headless UI** — Listbox, Combobox, Disclosure
- **Ariakit** — Highly accessible compound systems
- **React Aria Components** — Strong focus on accessibility
- Custom design systems — Form Field + Label + Error + Description, Card + Header + Body + Footer

---

## 13. Best Practices Summary

- Keep the parent focused on state and coordination.
- Make child components primarily responsible for rendering and accessibility attributes.
- Support controlled and uncontrolled modes.
- Provide clear error messages when components are used incorrectly.
- Prefer context over `cloneElement` and `React.Children` mapping.
- Design the API so that the most common usage is concise and advanced usage remains possible.
- Document the expected composition structure clearly.

When applied correctly, the Compound Components pattern produces highly reusable, accessible, and developer-friendly React components that scale well in design systems and complex applications.

---

*Document generated from conversation notes — December 2026*
